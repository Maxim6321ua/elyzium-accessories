from endstone import Player
from endstone.form import ActionForm

from . import catalog, wear
from .catalog import GROUPS
from .i18n import T, lang_of, tr  # noqa: F401

ICON_BACK = "textures/items/arrow"
ICON_CANCEL = "textures/ui/cancel"


def open_menu(plugin, player: Player, on_back=None) -> None:
    worn = plugin.store.get(wear.player_key(player))
    lines = [
        tr(player, 'ely.accessories.ui.open_menu.4'),
        tr(player, 'ely.accessories.ui.open_menu.5'),
    ]
    lang = lang_of(player)
    for slot, _title, _ in catalog.SLOTS:
        title = catalog.slot_title(slot, lang)
        piece = catalog.BY_ID.get(worn.get(slot) or "")
        if piece is None:
            lines.append(tr(player, 'ely.accessories.ui.open_menu.6', title))
        else:
            lines.append(f"§f{title}: §e{catalog.name_for(piece, lang)}")
    form = ActionForm(title=T('ely.accessories.ui.open_menu.1'), content="\n".join(lines))
    for slot, _title, icon in catalog.SLOTS:
        form.add_button(
            f"§2{catalog.slot_title(slot, lang)}",
            icon=icon,
            on_click=lambda p, s=slot: open_slot(plugin, p, s, on_back),
        )
    form.add_button(
        T('ely.accessories.ui.open_menu.2'),
        icon=ICON_CANCEL,
        on_click=lambda p: _after(plugin, p, wear.clear_all(plugin, p), lambda q: open_menu(plugin, q, on_back)),
    )
    if on_back is not None:
        form.add_button(T('ely.accessories.ui.open_slot.3'), icon=ICON_BACK, on_click=on_back)
    else:
        form.add_button(T('ely.accessories.ui.open_menu.3'), icon=ICON_CANCEL)
    player.send_form(form)


def open_slot(plugin, player: Player, slot: str, on_back) -> None:
    title = catalog.slot_title(slot, lang_of(player))
    form = ActionForm(title=f"§l§6{title}", content=T('ely.accessories.ui.open_slot.1'))
    back = lambda p: open_slot(plugin, p, slot, on_back)  # noqa: E731
    seen: set[str] = set()
    for piece in catalog.PIECES:
        if piece.slot != slot:
            continue
        if piece.group:
            if piece.group in seen:
                continue
            seen.add(piece.group)
            group = GROUPS[piece.group]
            form.add_button(
                _label(plugin, player, catalog.name_for(group, lang_of(player)), group.rank, _group_worn(plugin, player, group.id)),
                icon=group.icon,
                on_click=lambda p, gid=group.id: open_group(plugin, p, gid, on_back),
            )
            continue
        form.add_button(
            _label(plugin, player, catalog.name_for(piece, lang_of(player)), piece.rank, _worn_id(plugin, player, slot) == piece.id),
            icon=piece.icon,
            on_click=lambda p, pid=piece.id: _wear(plugin, p, pid, back),
        )
    form.add_button(
        T('ely.accessories.ui.open_slot.2'),
        icon=ICON_CANCEL,
        on_click=lambda p: _after(plugin, p, wear.clear_slot(plugin, p, slot), back),
    )
    form.add_button(T('ely.accessories.ui.open_slot.3'), icon=ICON_BACK, on_click=lambda p: open_menu(plugin, p, on_back))
    player.send_form(form)


def open_group(plugin, player: Player, group_id: str, on_back) -> None:
    group = GROUPS[group_id]
    form = ActionForm(title=f"§l§6{catalog.name_for(group, lang_of(player))}", content=T('ely.accessories.ui.open_group.1'))
    back = lambda p: open_group(plugin, p, group_id, on_back)  # noqa: E731
    worn = _worn_id(plugin, player, group.slot)
    for piece in catalog.of_group(group_id):
        form.add_button(
            _label(plugin, player, catalog.name_for(piece, lang_of(player)), piece.rank, worn == piece.id),
            icon=piece.icon,
            on_click=lambda p, pid=piece.id: _wear(plugin, p, pid, back),
        )
    form.add_button(T('ely.accessories.ui.open_slot.3'), icon=ICON_BACK, on_click=lambda p: open_slot(plugin, p, group.slot, on_back))
    player.send_form(form)


def _wear(plugin, player: Player, piece_id: str, reopen) -> None:
    _after(plugin, player, wear.equip(plugin, player, piece_id), reopen)


def _after(plugin, player: Player, message: str, reopen) -> None:
    player.send_message(message)
    reopen(player)


def _worn_id(plugin, player: Player, slot: str) -> str | None:
    return plugin.store.get(wear.player_key(player)).get(slot)


def _group_worn(plugin, player: Player, group_id: str) -> bool:
    worn = _worn_id(plugin, player, GROUPS[group_id].slot)
    return any(piece.id == worn for piece in catalog.of_group(group_id))


def _label(plugin, player: Player, name: str, rank: str, worn: bool) -> str:
    piece_rank = catalog.weight(rank)
    if piece_rank > wear.rank_weight(plugin, player):
        return f"§8{name} §a({catalog.rank_name(rank, lang_of(player))})"
    if worn:
        return tr(player, 'ely.accessories.ui.label.1', name)
    return f"§2{name}"
