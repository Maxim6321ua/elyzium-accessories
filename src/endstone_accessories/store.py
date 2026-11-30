import json
from pathlib import Path

from .catalog import SLOTS

EMPTY = {slot: None for slot, _, _ in SLOTS}


class Store:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.data: dict[str, dict[str, str | None]] = {}
        if path.exists():
            try:
                raw = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                raw = {}
            if isinstance(raw, dict):
                self.data = {str(key): self._row(value) for key, value in raw.items()}

    def get(self, key: str) -> dict[str, str | None]:
        return dict(self.data.get(key) or EMPTY)

    def put(self, key: str, worn: dict[str, str | None]) -> None:
        self.data[key] = self._row(worn)
        self.save()

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.data, ensure_ascii=False, indent=2), encoding="utf-8")

    @staticmethod
    def _row(value) -> dict[str, str | None]:
        source = value if isinstance(value, dict) else {}
        row = {slot: source.get(slot) or None for slot, _, _ in SLOTS}
        # Прапор раніше лежав у слоті тіла і знімав одяг.
        body = row.get("body")
        if isinstance(body, str) and body.startswith("ilusium:prapor_"):
            if not row.get("flag"):
                row["flag"] = body
            row["body"] = None
        return row
