import json
from datetime import datetime, timezone
from pathlib import Path
import urllib.request

url = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=17.8962&longitude=-62.8498"
    "&current=temperature_2m,wind_speed_10m,wind_direction_10m,weather_code"
    "&timezone=America/St_Barthelemy"
)
with urllib.request.urlopen(url, timeout=15) as resp:
    data = json.loads(resp.read().decode("utf-8"))

out = {
    "fetched_at_utc": datetime.now(timezone.utc).isoformat(),
    "location": "Gustavia, Saint-Barthélemy (97133)",
    "current": data.get("current", {}),
}
target = Path.home() / "Projets/SBT/NEWWORLD/live_sbh.json"
target.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
print("Mis à jour :", target)
