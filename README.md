# Accessories — Elyzium

**English** · [Українська](README.uk.md)

Cosmetic wardrobe: hats, flags, wings, pets and more, unlocked by rank.

## Features
- 8 slots (head, body, flag, hand, feet, legs, back, pet)
- Rank-based access (works with elyzium-ranks)
- Synced to the player model through the accessories pack

## Installation
1. Open **Releases** on the right and download **`endstone_accessories-1.0.0-py3-none-any.whl`** from the latest release.
2. Copy the `.whl` file into the `plugins/` folder of your [Endstone](https://github.com/EndstoneMC/endstone) server.
3. Restart the server. In the console you should see `Enabling accessories`.

**Requirements:** Endstone 0.11 or newer, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Other Elyzium plugins
- **elyzium-ranks** — optional, enables extra features

## Commands
| Command | What it does | Usage |
|---|---|---|
| `/accessories` | Accessory wardrobe | `/accessories` |

## Permissions
| Permission | Gives | Default |
|---|---|---|
| `accessories.use` | Open the accessory wardrobe | everyone |
| `accessories.bypass` | All accessories regardless of rank | operators |

Grant permissions with any permission plugin (on Elyzium: [elyzium-ranks](https://github.com/Maxim6321ua/elyzium-ranks), `/rank`).

## Configuration
No config file.

## Languages
Every text is a lang key `ely.*`: players whose game is in Ukrainian see Ukrainian, everyone else sees English. Server-side texts use the `lang.json` bundled in the wheel. Forms and translatable chat messages are translated by the client, so install the **Elyzium Texts** resource pack from [elyzium-i18n](https://github.com/Maxim6321ua/elyzium-i18n) (without it players see raw keys like `ely.arena.title`).

## Notes
Needs the **elyzium-accessories-pack** (BP + RP) for the models.

## Building from source
```bash
pip install build
python -m build --wheel   # the wheel appears in dist/
```

---
Private repository of Timoxa Craft Studio (TCS). Part of the Elyzium Network plugin set.
