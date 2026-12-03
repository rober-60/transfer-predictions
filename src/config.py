import os
from pathlib import Path


def _load_env(path: Path) -> None:
    """Wczytuje zmienne KLUCZ=wartość z pliku .env (bez nadpisywania istniejących)."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_env(Path(__file__).resolve().parent.parent / ".env")

API_FOOTBALL_KEY = os.environ.get("API_FOOTBALL_KEY")
if not API_FOOTBALL_KEY:
    raise RuntimeError("Brak API_FOOTBALL_KEY - skopiuj .env.example do .env i wpisz klucz.")

CLUB_ID_MAPPING = {
    "281": {"api_id": 50, "name": "Manchester City"},
    "985": {"api_id": 33, "name": "Manchester United"},
    "11": {"api_id": 42, "name": "Arsenal"},
    "31": {"api_id": 40, "name": "Liverpool"}
}

# CLUB_ID_MAPPING = {"281": {"api_id": 50, "name": "Manchester City"}}