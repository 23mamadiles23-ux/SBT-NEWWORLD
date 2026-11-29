import json, numpy as np, rasterio
from pathlib import Path
from PIL import Image, ImageDraw

base = Path.home() / "Projets/SBT/NEWWORLD"
cfg = json.loads((base / "data/world_config.json").read_text())
t = cfg["theme"]
h2r = lambda h: tuple(int(h.lstrip("#")[i:i+2], 16) for i in (0, 2, 4))
with rasterio.open(Path.home() / "sbh_unifie/assets/mnt_st_barth.tif") as src:
    elev = src.read(1).astype(np.float32)
    nodata, tr, crs = src.nodata, src.transform, src.crs

land = np.isfinite(elev) & (elev > 0.1) & ((elev != nodata) if nodata is not None else True)
vals = elev[land]
vmin, vmax = float(np.percentile(vals, 5)), float(np.percentile(vals, 99.8))
norm = (np.clip((elev - vmin) / max(vmax - vmin, 1e-6), 0.0, 1.0)) ** 1.75
gy, gx = np.gradient(np.where(land, elev, 0.0))
shade = np.clip(0.70 + 0.40 * (gx - gy) / (np.max(np.abs(gx)) + 1e-5), 0.50, 1.25)

rgb = np.zeros((*elev.shape, 3), dtype=np.float32)
rgb[:, :] = np.array(h2r(t["background"]), dtype=np.float32)
coast = (~land) & (np.roll(land,1,0) | np.roll(land,-1,0) | np.roll(land,1,1) | np.roll(land,-1,1))
rgb[coast] = np.array(h2r(t["royal_blue_bright"]), dtype=np.float32)
mix = (1.0 - norm[...,None])*np.array(h2r(t["volcanic_gray"]), dtype=np.float32) + norm[...,None]*np.array(h2r(t["gold"]), dtype=np.float32)
rgb[land] = np.clip(mix[land] * shade[land, None], 0, 255)
img = Image.fromarray(rgb.astype(np.uint8), mode="RGB")
sc = min(1.0, 1400 / img.width)
if sc < 1.0:
    img = img.resize((int(img.width*sc), int(img.height*sc)), Image.Resampling.BILINEAR)
draw = ImageDraw.Draw(img)
for z in cfg.get("zones", []):
    try:
        if crs and str(crs) != "EPSG:4326":
            from rasterio.warp import transform as rtr
            xs, ys = rtr("EPSG:4326", crs, [z["lon"]], [z["lat"]])
            px_f, py_f = ~tr * (xs[0], ys[0])
        else:
            px_f, py_f = ~tr * (z["lon"], z["lat"])
        px, py = int(round(px_f*sc)), int(round(py_f*sc))
        if 0 <= px < img.width and 0 <= py < img.height:
            draw.ellipse((px-6, py-6, px+6, py+6), fill=h2r(t["imperial_red_bright"]), outline=h2r(t["background"]), width=2)
            draw.text((px+9, py-6), f"{z['name']} ({z.get('elevation_m', '?')}m)", fill=h2r(t["light_text_subtle"]))
    except Exception:
        pass
out = base / "data/relief_sbh.png"
img.save(out)
print("OK relief_sbh.png")
