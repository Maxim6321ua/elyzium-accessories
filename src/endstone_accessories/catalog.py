from dataclasses import dataclass

# Вага збігається з рангами в endstone-ranks. Вищий ранг успадковує нижчі.
RANK_WEIGHT = {
    "player": 0,
    "gladiator": 10,
    "content_maker": 11,
    "champion": 20,
    "legend": 30,
    "king": 40,
}

RANK_NAME = {
    "player": "Гравець",
    "gladiator": "Гладіатор",
    "content_maker": "Контент мейкер",
    "champion": "Чемпіон",
    "legend": "Легенда",
    "king": "Білий король",
}

SLOTS = (
    ("head", "Голова", "textures/items/hlapa_fermera"),
    ("body", "Тіло", "textures/items/futbolka_67"),
    ("flag", "Прапор", "textures/items/prapor_ukraine"),
    ("hand", "Рука", "textures/items/sablya"),
    ("feet", "Взуття", "textures/items/choboti_kota"),
    ("legs", "Ноги", "textures/items/plyazhni_shorty"),
    ("back", "Спина", "textures/items/papuga_red"),
    ("pet", "Пет", "textures/items/pet_pesyk"),
)

HELD_ATTRS = ("helmet", "chestplate", "leggings", "boots", "item_in_off_hand")


@dataclass(frozen=True)
class Piece:
    id: str
    name: str
    slot: str
    rank: str
    icon: str
    group: str | None = None


@dataclass(frozen=True)
class Group:
    id: str
    name: str
    slot: str
    rank: str
    icon: str


PIECES: tuple[Piece, ...] = (
    Piece("ilusium:ochiynik", "Ошийник", "head", "gladiator", "textures/items/ochiynik"),
    Piece("ilusium:hlapa_bati_gona", "Шляпа баті гона", "head", "gladiator", "textures/items/hlapa_bati_gona"),
    Piece("ilusium:ochki_botana", "Очки ботана", "head", "champion", "textures/items/ochki_botana"),
    Piece("ilusium:ochki_kyznica", "Очки кузнеца", "head", "champion", "textures/items/ochki_kyznica"),
    Piece("ilusium:vychka_purple", "Фіолетові", "head", "legend", "textures/items/vychka_purple", "ears"),
    Piece("ilusium:vychka_red", "Червоні", "head", "legend", "textures/items/vychka_red", "ears"),
    Piece("ilusium:vychka_blue", "Сині", "head", "legend", "textures/items/vychka_blue", "ears"),
    Piece("ilusium:vychka_pink", "Рожеві", "head", "legend", "textures/items/vychka_pink", "ears"),
    Piece("ilusium:vychka_yellow", "Жовті", "head", "legend", "textures/items/vychka_yellow", "ears"),
    Piece("ilusium:vychka_orange", "Помаранчеві", "head", "legend", "textures/items/vychka_orange", "ears"),
    Piece("ilusium:vychka_green", "Зелені", "head", "legend", "textures/items/vychka_green", "ears"),
    Piece("ilusium:helmet_withi", "Шляпа відьми", "head", "legend", "textures/items/helmet_withi"),
    Piece("ilusium:hlapa_fermera", "Шляпа фермера (Луффі)", "head", "king", "textures/items/hlapa_fermera"),
    Piece("ilusium:prapor_ukraine", "Україна", "flag", "player", "textures/items/prapor_ukraine"),
    Piece("ilusium:prapor_poland", "Польща", "flag", "player", "textures/items/prapor_poland"),
    Piece("ilusium:prapor_japan", "Японія", "flag", "player", "textures/items/prapor_japan"),
    Piece("ilusium:prapor_germany", "Німеччина", "flag", "player", "textures/items/prapor_germany"),
    Piece("ilusium:prapor_america", "США", "flag", "player", "textures/items/prapor_america"),
    Piece("ilusium:prapor_lgbt", "Веселка", "flag", "player", "textures/items/prapor_lgbt"),
    Piece("ilusium:futbolka_67", "Футболка 67", "body", "gladiator", "textures/items/futbolka_67"),
    Piece("ilusium:nakidka_smerti", "Плащ смерті", "body", "champion", "textures/items/nakidka_smerti"),
    Piece("ilusium:fartuh", "Фартух", "body", "champion", "textures/items/fartuh"),
    Piece("ilusium:narychniy_kompas", "Компас", "hand", "player", "textures/items/narychniy_kompas"),
    Piece("ilusium:sablya", "Сабля", "hand", "gladiator", "textures/items/sablya"),
    Piece("ilusium:kybiki_tnt", "Кубики ТНТ", "feet", "player", "textures/items/kybiki_tnt"),
    Piece("ilusium:choboti_kota", "Сапоги кота", "feet", "gladiator", "textures/items/choboti_kota"),
    # Партія 1 (10.11.2026). Нові — лише в кінець: номер = позиція в PIECES.
    Piece("ilusium:nadyvniy_krug", "Надувний круг", "legs", "gladiator", "textures/items/nadyvniy_krug"),
    Piece("ilusium:plyazhni_shorty", "Пляжні шорти", "legs", "player", "textures/items/plyazhni_shorty"),
    Piece("ilusium:papuga_red", "Червоний", "back", "champion", "textures/items/papuga_red", "parrot"),
    Piece("ilusium:papuga_blue", "Синій", "back", "champion", "textures/items/papuga_blue", "parrot"),
    Piece("ilusium:papuga_green", "Зелений", "back", "champion", "textures/items/papuga_green", "parrot"),
    Piece("ilusium:papuga_cyan", "Бірюзовий", "back", "champion", "textures/items/papuga_cyan", "parrot"),
    Piece("ilusium:papuga_gray", "Сірий", "back", "champion", "textures/items/papuga_gray", "parrot"),
    Piece("ilusium:monokl", "Монокль золотий", "head", "champion", "textures/items/monokl"),
    Piece("ilusium:navushnyky_black", "Чорні", "head", "player", "textures/items/navushnyky_black", "headphones"),
    Piece("ilusium:navushnyky_white", "Білі", "head", "player", "textures/items/navushnyky_white", "headphones"),
    Piece("ilusium:navushnyky_red", "Червоні", "head", "player", "textures/items/navushnyky_red", "headphones"),
    Piece("ilusium:navushnyky_blue", "Сині", "head", "player", "textures/items/navushnyky_blue", "headphones"),
    Piece("ilusium:navushnyky_pink", "Рожеві", "head", "player", "textures/items/navushnyky_pink", "headphones"),
    Piece("ilusium:molot", "Молот", "hand", "champion", "textures/items/molot"),
    Piece("ilusium:kachyni_lapy", "Качині лапи", "feet", "champion", "textures/items/kachyni_lapy"),
    # Партія 2 (10.11.2026).
    Piece("ilusium:tapky_pink", "Рожеві", "feet", "player", "textures/items/tapky_pink", "slippers"),
    Piece("ilusium:tapky_blue", "Сині", "feet", "player", "textures/items/tapky_blue", "slippers"),
    Piece("ilusium:tapky_gray", "Сірі", "feet", "player", "textures/items/tapky_gray", "slippers"),
    Piece("ilusium:tapky_green", "Зелені", "feet", "player", "textures/items/tapky_green", "slippers"),
    Piece("ilusium:zalizniy_kulak", "Залізний кулак", "hand", "gladiator", "textures/items/zalizniy_kulak"),
    Piece("ilusium:sokyra", "Сокира", "hand", "gladiator", "textures/items/sokyra"),
    Piece("ilusium:shorty_america", "Шорти в стилі Америки", "legs", "gladiator", "textures/items/shorty_america"),
    Piece("ilusium:okulyary_black", "Чорні", "head", "gladiator", "textures/items/okulyary_black", "glasses"),
    Piece("ilusium:okulyary_red", "Червоні", "head", "gladiator", "textures/items/okulyary_red", "glasses"),
    Piece("ilusium:okulyary_blue", "Сині", "head", "gladiator", "textures/items/okulyary_blue", "glasses"),
    Piece("ilusium:okulyary_yellow", "Жовті", "head", "gladiator", "textures/items/okulyary_yellow", "glasses"),
    Piece("ilusium:trisnutyi_cherep", "Тріснутий череп", "head", "legend", "textures/items/trisnutyi_cherep"),
    Piece("ilusium:kryla_white", "Білі", "back", "king", "textures/items/kryla_white", "wings"),
    Piece("ilusium:kryla_black", "Чорні", "back", "king", "textures/items/kryla_black", "wings"),
    Piece("ilusium:kryla_gold", "Золоті", "back", "king", "textures/items/kryla_gold", "wings"),
    # Партія 3 (10.11.2026).
    Piece("ilusium:velyki_krosivky", "Великі кросівки", "feet", "champion", "textures/items/velyki_krosivky"),
    Piece("ilusium:maska_mobiv_creeper", "Кріпер", "head", "champion", "textures/items/maska_mobiv_creeper", "mob_masks"),
    Piece("ilusium:maska_mobiv_zombie", "Зомбі", "head", "champion", "textures/items/maska_mobiv_zombie", "mob_masks"),
    Piece("ilusium:maska_mobiv_skeleton", "Скелет", "head", "champion", "textures/items/maska_mobiv_skeleton", "mob_masks"),
    Piece("ilusium:maska_mobiv_enderman", "Ендермен", "head", "champion", "textures/items/maska_mobiv_enderman", "mob_masks"),
    Piece("ilusium:mishechok_zolota", "Мішечок золота", "hand", "legend", "textures/items/mishechok_zolota"),
    Piece("ilusium:kryzhani_choboty", "Крижані чоботи", "feet", "legend", "textures/items/kryzhani_choboty"),
    Piece("ilusium:choboty_vognyu", "Чоботи вогню", "feet", "legend", "textures/items/choboty_vognyu"),
    Piece("ilusium:maska_oni_red", "Червона", "head", "legend", "textures/items/maska_oni_red", "oni_masks"),
    Piece("ilusium:maska_oni_blue", "Синя", "head", "legend", "textures/items/maska_oni_blue", "oni_masks"),
    Piece("ilusium:maska_oni_black", "Чорна", "head", "legend", "textures/items/maska_oni_black", "oni_masks"),
    Piece("ilusium:maska_oni_white", "Біла", "head", "legend", "textures/items/maska_oni_white", "oni_masks"),
    Piece("ilusium:chereviky_blyskavky", "Черевики-блискавки", "feet", "king", "textures/items/chereviky_blyskavky"),
    # Пети (11.11.2026): літають біля правого плеча, слот «Пет».
    Piece("ilusium:pet_pesyk", "Песик", "pet", "gladiator", "textures/items/pet_pesyk"),
    Piece("ilusium:pet_kotyk", "Котик", "pet", "gladiator", "textures/items/pet_kotyk"),
    Piece("ilusium:pet_zombi", "Зомбі міні", "pet", "champion", "textures/items/pet_zombi"),
    Piece("ilusium:pet_skelet", "Скелет міні", "pet", "champion", "textures/items/pet_skelet"),
    Piece("ilusium:pet_kriper", "Кріпер міні", "pet", "champion", "textures/items/pet_kriper"),
    Piece("ilusium:pet_dron", "Дрон", "pet", "legend", "textures/items/pet_dron"),
    Piece("ilusium:pet_robot_zakhysnyk", "Робот-захисник", "pet", "king", "textures/items/pet_robot_zakhysnyk"),
    Piece("ilusium:pet_robot_ruinivnyk", "Робот-руйнівник", "pet", "king", "textures/items/pet_robot_ruinivnyk"),
    Piece("ilusium:pet_robot_didzhei", "Робот-діджей", "pet", "king", "textures/items/pet_robot_didzhei"),
)

GROUPS = {
    "ears": Group("ears", "Вушка", "head", "legend", "textures/items/vychka_purple"),
    "headphones": Group("headphones", "Навушники", "head", "player", "textures/items/navushnyky_black"),
    "parrot": Group("parrot", "Папуга на плече", "back", "champion", "textures/items/papuga_red"),
    "slippers": Group("slippers", "Тапки", "feet", "player", "textures/items/tapky_pink"),
    "glasses": Group("glasses", "Окуляри", "head", "gladiator", "textures/items/okulyary_black"),
    "wings": Group("wings", "Крила", "back", "king", "textures/items/kryla_white"),
    "mob_masks": Group("mob_masks", "Маска мобів", "head", "champion", "textures/items/maska_mobiv_creeper"),
    "oni_masks": Group("oni_masks", "Маска оні", "head", "legend", "textures/items/maska_oni_red"),
}

BY_ID = {piece.id: piece for piece in PIECES}
IDS = frozenset(BY_ID)
# 0 — нічого не надіто. Номер стабільний: порядок PIECES.
INDEX = {piece.id: index for index, piece in enumerate(PIECES, start=1)}


def weight(rank: str) -> int:
    return RANK_WEIGHT.get(rank, 0)


def _lang(kind: str, key: str, uk: str, lang: str) -> str:
    """Ukrainian names live here; other languages read ely.acc.<kind>.<id> from the lang files."""
    if lang == "uk":
        return uk
    from .i18n import text  # noqa: PLC0415

    lang_key = f"ely.acc.{kind}.{key}"
    value = text(lang, lang_key)
    return uk if value == lang_key else value


def rank_name(rank: str, lang: str = "uk") -> str:
    return _lang("rank", rank, RANK_NAME.get(rank, rank), lang)


def name_for(obj, lang: str = "uk") -> str:
    """Piece or Group name in the reader's language."""
    if isinstance(obj, Piece):
        return _lang("piece", obj.id.split(":")[-1], obj.name, lang)
    return _lang("group", obj.id, obj.name, lang)


def slot_title(slot: str, lang: str = "uk") -> str:
    uk = next((name for sid, name, _ in SLOTS if sid == slot), slot)
    return _lang("slot", slot, uk, lang)


def of_slot(slot: str) -> list[Piece]:
    return [piece for piece in PIECES if piece.slot == slot and piece.group is None]


def of_group(group: str) -> list[Piece]:
    return [piece for piece in PIECES if piece.group == group]


def piece_index(item_id: str | None) -> int:
    return INDEX.get(item_id or "", 0)
