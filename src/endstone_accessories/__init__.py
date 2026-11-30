import time

from endstone import Player
from endstone.command import Command, CommandSender
from endstone.event import (
    ActorKnockbackEvent,
    PacketSendEvent,
    PlayerDeathEvent,
    PlayerDropItemEvent,
    PlayerItemConsumeEvent,
    PlayerJoinEvent,
    PlayerRespawnEvent,
    event_handler,
)
from endstone.util import Vector
from endstone.plugin import Plugin

from . import ui, wear
from .store import Store
from .i18n import T, tr  # noqa: F401

MOB_EQUIPMENT_PACKET = 31


def _uvarint(value: int) -> bytes:
    out = bytearray()
    while True:
        byte = value & 0x7F
        value >>= 7
        if value:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            return bytes(out)


def _read_uvarint(data: bytes) -> tuple[int, int] | None:
    value = shift = 0
    for index, byte in enumerate(data[:10]):
        value |= (byte & 0x7F) << shift
        shift += 7
        if byte < 0x80:
            return value, index + 1
    return None

__all__ = ["AccessoriesPlugin"]


class AccessoriesPlugin(Plugin):
    prefix = "Accessories"
    api_version = "0.11"
    soft_depend = ["ranks"]

    commands = {
        "accessories": {
            "description": "ely.cmd.accessories",
            "usages": ["/accessories"],
            "permissions": ["accessories.use"],
        }
    }

    permissions = {
        "accessories.use": {
            "description": "Відкриття гардероба аксесуарів",
            "default": True,
        },
        "accessories.bypass": {
            "description": "Усі аксесуари незалежно від рангу",
            "default": "op",
        },
    }

    def on_enable(self) -> None:
        self.store = Store(self.data_folder / "worn.json")
        # Поки мітка в майбутньому, аксесуари не одягаються знову (щоб не випали при смерті).
        self._hold: dict[str, float] = {}
        self.register_events(self)
        self.get_command("accessories").executor = self
        self.server.scheduler.run_task(self, self._refresh, delay=40, period=40)
        for player in self.server.online_players:
            self.server.scheduler.run_task(self, lambda p=player: wear.apply(self, p), delay=20)
        self.logger.info("Аксесуари увімкнено.")

    def on_disable(self) -> None:
        self.server.scheduler.cancel_tasks(self)

    def on_command(self, sender: CommandSender, command: Command, args: list[str]) -> bool:
        if not isinstance(sender, Player):
            sender.send_message(tr(sender, 'ely.accessories.__init__.on_command.1'))
            return True
        ui.open_menu(self, sender)
        return True

    @event_handler
    def on_join(self, event: PlayerJoinEvent) -> None:
        player = event.player
        self._hold.pop(wear.player_key(player), None)
        self.server.scheduler.run_task(self, lambda p=player: wear.apply(self, p), delay=20)

    @event_handler
    def on_death(self, event: PlayerDeathEvent) -> None:
        player = event.player
        key = wear.player_key(player)
        # Не скорочувати довгу невидимість: інакше косметика з'явиться посеред ефекту.
        self._hold[key] = max(self._hold.get(key, 0), time.monotonic() + 30)
        wear.clear_equipped(player)

    @event_handler
    def on_respawn(self, event: PlayerRespawnEvent) -> None:
        player = event.player
        key = wear.player_key(player)
        if self._hold.get(key, 0) > time.monotonic() + 30:
            return
        self._hold.pop(key, None)
        self.server.scheduler.run_task(self, lambda p=player: wear.apply(self, p), delay=10)

    @event_handler
    def on_knockback(self, event: ActorKnockbackEvent) -> None:
        # Удар не має зривати гравітацію і викидати гравця в небо.
        if not isinstance(event.actor, Player):
            return
        kb = event.knockback
        if kb.y > 0.8:
            event.knockback = Vector(kb.x, 0.4, kb.z)

    @event_handler
    def on_drop(self, event: PlayerDropItemEvent) -> None:
        if wear.is_cosmetic(event.item):
            event.cancel()

    def set_hidden(self, player: Player, hidden: bool, seconds: float = 10**6) -> None:
        """Ховає косметику, поки триває невидимість. Збережений вибір не стирається."""
        key = wear.player_key(player)
        if hidden:
            self._hold[key] = time.monotonic() + seconds
            wear.clear_equipped(player)
            self._hide_hand(player)
            return
        self._hold.pop(key, None)
        wear.apply(self, player)
        self._show_hand(player)

    # ---- held item of invisible players ----
    # Invisibility hides the body but Bedrock still draws the item in hand. Every MobEquipment
    # packet about an invisible player going to someone else gets an empty hand instead.
    # Layout (protocol lib of the proxy): runtime id (unsigned varlong), item (air = one 0x00 byte),
    # inventory slot, hotbar slot, container id (one byte each).

    def _is_hidden(self, player: Player) -> bool:
        return time.monotonic() < self._hold.get(wear.player_key(player), 0) and not player.is_dead

    def _air_packet(self, runtime_id: int, slots: bytes = b"\x00\x00\x00") -> bytes:
        return _uvarint(runtime_id) + b"\x00" + slots

    def _hide_hand(self, player: Player) -> None:
        try:
            runtime_id = player.runtime_id
            slot = int(player.inventory.held_item_slot) & 0xFF
            dimension = player.location.dimension.name
        except Exception:
            return
        packet = self._air_packet(runtime_id, bytes([slot, slot, 0]))
        for other in list(self.server.online_players):
            try:
                if other.runtime_id == runtime_id or other.location.dimension.name != dimension:
                    continue
                other.send_packet(MOB_EQUIPMENT_PACKET, packet)
            except Exception:
                continue

    def _show_hand(self, player: Player) -> None:
        # Re-selecting the same hotbar slot makes the server broadcast the real item again.
        try:
            inventory = player.inventory
            inventory.held_item_slot = inventory.held_item_slot
        except Exception:
            pass

    @event_handler
    def on_packet_send(self, event: PacketSendEvent) -> None:
        if event.packet_id != MOB_EQUIPMENT_PACKET or not self._hold:
            return
        payload = event.payload
        parsed = _read_uvarint(payload)
        if parsed is None or len(payload) < parsed[1] + 4:
            return
        runtime_id, _ = parsed
        try:
            if event.player is not None and event.player.runtime_id == runtime_id:
                return  # the player always sees their own hand
        except Exception:
            return
        for player in self.server.online_players:
            try:
                if player.runtime_id != runtime_id:
                    continue
            except Exception:
                continue
            if self._is_hidden(player):
                event.payload = self._air_packet(runtime_id, payload[-3:])
            return

    @event_handler
    def on_consume(self, event: PlayerItemConsumeEvent) -> None:
        player = event.player
        item = event.item
        if wear.is_milk(item):
            # Довга мітка — це /vanish, молоко її не знімає.
            key = wear.player_key(player)
            if self._hold.get(key, 0) - time.monotonic() < 10000:
                self.set_hidden(player, False)
            return
        seconds = wear.invisibility_seconds(item)
        if seconds is not None:
            self.set_hidden(player, True, seconds + 1)

    def _refresh(self) -> None:
        now = time.monotonic()
        for player in list(self.server.online_players):
            key = wear.player_key(player)
            if now < self._hold.get(key, 0):
                wear.clear_equipped(player)
                # Players who just came into view got the real item with the spawn packet.
                if not player.is_dead:
                    self._hide_hand(player)
                continue
            if key in self._hold:
                # Invisibility ran out on its own: show the hand again.
                self._hold.pop(key, None)
                self._show_hand(player)
            wear.apply(self, player)
