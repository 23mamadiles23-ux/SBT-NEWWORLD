import json
from pathlib import Path
import matplotlib.pyplot as plt
from PIL import Image

candidats_geojson = [
Path.home() / "Projets/SBT/stbarth_raw.geojson",
Path.home() / "sbh_unifie/assets/stbarth_raw.geojson",
Path.home() / "sbh_unifie/stbarth_raw.geojson",
]
geojson_path = next((p for p in candidats_geojson if p.exists()), None)

candidats_img = [
Path.home() / "Projets/SBT/NEWWORLD/relief_sbh_full.png",
Path.home() / "Projets/SBT/relief_sbh_full.png",
Path.home() / "sbh_unifie/assets/relief_sbh_full.png",
Path.home() / "sbh_unifie/assets/relief_sbh.png",
]
img_path = next((p for p in candidats_img if p.exists()), None)

if not geojson_path:
trouves = list(Path.home().rglob("stbarth_raw.geojson"))
geojson_path = trouves[0] if trouves else None

if not img_path:
trouves_img = list(Path.home().rglob("*relief_sbh*.png"))
img_path = trouves_img[0] if trouves_img else None

if not geojson_path or not img_path:
raise FileNotFoundError(f"Manquant -> geojson: {geojson_path}, image: {img_path}")

LON_MIN, LON_MAX = -62.885, -62.785
LAT_MIN, LAT_MAX = 17.870, 17.935

with open(geojson_path, "r", encoding="utf-8") as f:
data = json.load(f)

lignes = []
for feat in data.get("features", []):
geom = feat.get("geometry") or {}
gtype = geom.get("type")
coords = geom.get("coordinates")
if not coords:
    continue
if gtype == "LineString":
    lignes.append(coords)
elif gtype == "MultiLineString":
    lignes.extend(coords)

img = Image.open(img_path)
fig, ax = plt.subplots(figsize=(12, 8), dpi=150)
fig.patch.set_facecolor("#0A0B10")
ax.set_facecolor("#0A0B10")

ax.imshow(img, extent=[LON_MIN, LON_MAX, LAT_MIN, LAT_MAX], aspect="auto")

for pts in lignes:
if len(pts) >= 2:
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot(xs, ys, color="#0A0B10", linewidth=2.4, alpha=0.85)
    ax.plot(xs, ys, color="#D4AF37", linewidth=1.2, alpha=0.95)

ax.set_xlim(LON_MIN, LON_MAX)
ax.set_ylim(LAT_MIN, LAT_MAX)
ax.axis("off")

sortie = Path.home() / "Projets/SBT/NEWWORLD/relief_sbh_routes.png"
sortie.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(sortie, dpi=150, bbox_inches="tight", pad_inches=0, facecolor="#0A0B10")
print(f"OK -> {sortie} ({len(lignes)} tracés depuis {geojson_path})")
