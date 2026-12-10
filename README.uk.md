# Аксесуари — Elyzium

[English](README.md) · **Українська**

Гардероб косметики: шапки, прапори, крила, пети та інше, доступ за рангом.

## Можливості
- 8 слотів (голова, тіло, прапор, рука, взуття, ноги, спина, пет)
- Доступ за рангом (разом з elyzium-ranks)
- Відображення на моделі гравця через пак аксесуарів

## Встановлення
1. Відкрийте **Releases** праворуч і завантажте **`endstone_accessories-1.0.0-py3-none-any.whl`** з останнього релізу.
2. Скопіюйте файл `.whl` у папку `plugins/` вашого сервера [Endstone](https://github.com/EndstoneMC/endstone).
3. Перезапустіть сервер. У консолі має з’явитися `Enabling accessories`.

**Вимоги:** Endstone 0.11 або новіший, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Інші плагіни Elyzium
- **elyzium-ranks** — необов’язково, дає додаткові можливості

## Команди
| Команда | Що робить | Використання |
|---|---|---|
| `/accessories` | Гардероб аксесуарів | `/accessories` |

## Дозволи
| Дозвіл | Що дає | За замовчуванням |
|---|---|---|
| `accessories.use` | Відкриття гардероба аксесуарів | усі |
| `accessories.bypass` | Усі аксесуари незалежно від рангу | оператори |

Дозволи видаються будь-яким плагіном дозволів (на Elyzium — [elyzium-ranks](https://github.com/Maxim6321ua/elyzium-ranks), `/rank`).

## Налаштування
Конфігу немає.

## Мови
Усі тексти — ключі `ely.*`: гравець з українською мовою гри бачить українську, решта — англійську. Серверні тексти беруться з `lang.json`, вшитого у wheel. Форми й перекладні повідомлення чату перекладає клієнт, тож встановіть пак ресурсів **Elyzium Texts** з [elyzium-i18n](https://github.com/Maxim6321ua/elyzium-i18n) (без нього гравці бачитимуть сирі ключі на кшталт `ely.arena.title`).

## Примітки
Потрібен **elyzium-accessories-pack** (BP + RP) з моделями.

## Збірка з вихідників
```bash
pip install build
python -m build --wheel   # wheel з’явиться в dist/
```

---

## 💬 Спільнота

Бета-збірки, баг-репорти та голосування за нові функції:

[![Discord](https://discord.com/api/guilds/1461404933600444530/widget.png?style=banner2)](https://discord.gg/xTBa3JYG8n) [![Telegram](https://timoxacraft.com/live/telegram.png)](https://t.me/addonsmaxim)

[![YouTube](https://timoxacraft.com/live/youtube.png)](https://www.youtube.com/@TimoxaCraftStudio) [![TikTok](https://timoxacraft.com/live/tiktok.png)](https://www.tiktok.com/@timoxacraftstudio)

[![Website](https://timoxacraft.com/live/site.png)](https://timoxacraft.com)

Знайшли баг або маєте ідею? Напишіть нам — оновлення виходять завдяки вашим відгукам.

Створено **Timoxa Craft Studio (TCS)** · частина набору плагінів Elyzium Network.
