from endstone import Player

from . import catalog
from .catalog import BY_ID, HELD_ATTRS
from .i18n import T, lang_of, tr  # noqa: F401


def player_key(player: Player) -> str:
    return player.xuid or str(player.unique_id)


def rank_weight(plugin, player: Player) -> int:
    if player.has_permission("accessories.bypass"):
        return 10_000
    ranks = _ranks(plugin)
    if ranks is None:
        return 0
    try:
        from endstone_ranks.service import player_id

        user = ranks.storage.users.get(player_id(player))
        if user is None:
            return 0
        return int(ranks.ranks.group_of(user).weight)
    except Exception:
        return 0


def _ranks(plugin):
    try:
        ranks = plugin.server.plugin_manager.get_plugin("ranks")
    except Exception:
        return None
    if ranks is None or not ranks.is_enabled:
        return None
    return ranks


def _stack_id(stack) -> str:
    try:
        return str(stack.type.id)
    except Exception:
        return ""


def is_menu_item(stack) -> bool:
    """Предмет головного меню лежить в хотбарі і не є косметикою."""
    item_id = _stack_id(stack)
    return item_id == "ilusium:main_menu" or item_id.endswith(":main_menu")


def is_cosmetic(stack) -> bool:
    if stack is None or is_menu_item(stack):
        return False
    return _stack_id(stack).startswith("ilusium:")


def allowed(plugin, player: Player, item_id: str | None):
    piece = BY_ID.get(item_id or "")
    if piece is None:
        return None
    if catalog.weight(piece.rank) > rank_weight(plugin, player):
        return None
    return piece


def equip(plugin, player: Player, item_id: str) -> str:
    piece = BY_ID.get(item_id)
    if piece is None:
        return tr(player, 'ely.accessories.wear.equip.2')
    if allowed(plugin, player, item_id) is None:
        return tr(player, 'ely.accessories.wear.equip.3', catalog.name_for(piece, lang_of(player)), catalog.rank_name(piece.rank, lang_of(player)))
    worn = plugin.store.get(player_key(player))
    worn[piece.slot] = piece.id
    plugin.store.put(player_key(player), worn)
    apply(plugin, player)
    return tr(player, 'ely.accessories.wear.equip.1', catalog.name_for(piece, lang_of(player)))


def clear_slot(plugin, player: Player, slot: str) -> str:
    worn = plugin.store.get(player_key(player))
    worn[slot] = None
    plugin.store.put(player_key(player), worn)
    apply(plugin, player)
    return tr(player, 'ely.accessories.wear.clear_slot.1')


def clear_all(plugin, player: Player) -> str:
    plugin.store.put(player_key(player), {})
    apply(plugin, player)
    return tr(player, 'ely.accessories.wear.clear_all.1')


def apply(plugin, player: Player) -> None:
    try:
        if not player.is_valid or player.is_dead:
            return
        key = player_key(player)
        worn = plugin.store.get(key)
        desired: dict[str, str | None] = {}
        dropped = False
        for slot, _, _ in catalog.SLOTS:
            piece = allowed(plugin, player, worn.get(slot))
            desired[slot] = piece.id if piece is not None else None
            if worn.get(slot) and desired[slot] is None:
                dropped = True
        if dropped:
            plugin.store.put(key, desired)
        _sync_tags(player, desired)
        _clear_cosmetic_items(player)
        _strip_carried(player)
    except Exception:
        return


def clear_equipped(player: Player) -> None:
    """Знімає моделі з кісток, щоб вони не випали. Збережений вибір лишається."""
    try:
        _sync_tags(player, {})
        _clear_cosmetic_items(player)
        _strip_carried(player)
    except Exception:
        return


def _sync_tags(player: Player, desired: dict[str, str | None]) -> None:
    """Одна мітка accsync_... каже клієнту весь набір. Старі acc_* скрипт стирає сам."""
    parts = []
    for slot, _, _ in catalog.SLOTS:
        parts.append(f"{slot}-{catalog.piece_index(desired.get(slot))}")
    token = "accsync_" + "_".join(parts)
    try:
        current = {str(tag) for tag in player.scoreboard_tags}
    except Exception:
        current = set()
    for tag in current:
        if tag.startswith("accsync_") and tag != token:
            try:
                player.remove_scoreboard_tag(tag)
            except Exception:
                pass
        elif tag.startswith("acc_"):
            try:
                player.remove_scoreboard_tag(tag)
            except Exception:
                pass
    if token not in current:
        player.add_scoreboard_tag(token)


def _clear_cosmetic_items(player: Player) -> None:
    """Прибирає службову річ і старі копії зі слотів. Броня і щит лишаються."""
    inv = player.inventory
    for attr in HELD_ATTRS:
        current = getattr(inv, attr)
        if is_cosmetic(current):
            setattr(inv, attr, None)


def _strip_carried(player: Player) -> None:
    """Removes cosmetic copies from the storage inventory. Armor and the off-hand stay put."""
    inv = player.inventory
    for index, stack in enumerate(list(inv.contents)):
        if index >= 36:
            break
        if is_cosmetic(stack):
            inv.set_item(index, None)


def invisibility_seconds(stack) -> int | None:
    """Скільки секунд триває випита невидимість. None — це не зілля невидимості."""
    if stack is None:
        return None
    blob = ""
    try:
        blob += str(stack.type.id).lower() + " "
    except Exception:
        pass
    try:
        blob += str(stack.translation_key).lower() + " "
    except Exception:
        pass
    try:
        blob += str(stack.nbt.to_dict()).lower()
    except Exception:
        pass
    if "invisibility" not in blob and "невидим" not in blob:
        return None
    if "long" in blob:
        return 480
    return 180


def is_milk(stack) -> bool:
    try:
        name = str(stack.type.id)
    except Exception:
        return False
    return name in {"minecraft:milk_bucket", "milk_bucket"}
