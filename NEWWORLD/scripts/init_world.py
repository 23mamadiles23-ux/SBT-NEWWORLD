import json
from pathlib import Path

data_dir = Path(__file__).resolve().parent.parent / "data"
world_file = data_dir / "world_config.json"

config = {
    "project": "SBT",
    "world": "NEWWORLD",
    "theme": {
        "background": "#0E0E12",
        "accents": ["#D4AF37", "#1ABC9C", "#F8F8F2"]
    },
    "zones": []
}

world_file.write_text(json.dumps(config, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Configuration générée : {world_file}")
