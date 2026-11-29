import json
from pathlib import Path

base_dir = Path(__file__).resolve().parent.parent
config_path = base_dir / "data" / "world_config.json"
out_html = base_dir / "data" / "newworld_preview.html"

cfg = json.loads(config_path.read_text(encoding="utf-8"))
theme = cfg["theme"]
zones = cfg["zones"]

markers_js = json.dumps(zones, ensure_ascii=False)
theme_js = json.dumps(theme, ensure_ascii=False)

html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>SBT — NEWWORLD Relief GPS Saint-Barthélemy</title>
<style>
  body {{
    margin: 0;
    background: {theme["background"]};
    color: {theme["light_text_subtle"]};
    font-family: system-ui, sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 20px;
  }}
  .panel {{
    background: {theme["dark_gray"]};
    border: 1px solid {theme["volcanic_gray"]};
    border-radius: 10px;
    padding: 16px 20px;
    max-width: 920px;
    width: 100%;
    box-sizing: border-box;
  }}
  h1 {{
    margin: 0 0 8px 0;
    font-size: 18px;
    color: {theme["gold"]};
  }}
  .sub {{
    font-size: 13px;
    color: {theme["light_text_subtle"]};
    margin-bottom: 14px;
  }}
  canvas {{
    width: 100%;
    height: 440px;
    display: block;
    background: {theme["royal_blue"]};
    border-radius: 8px;
    border: 1px solid {theme["volcanic_gray"]};
  }}
  .legend {{
    display: flex;
    flex-wrap: wrap;
    gap: 14px;
    margin-top: 12px;
    font-size: 12px;
    color: {theme["light_text_subtle"]};
  }}
  .dot {{
    display: inline-block;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    margin-right: 6px;
  }}
</style>
</head>
<body>
  <div class="panel">
    <h1>SBT / NEWWORLD — Carte GPS &amp; Relief Saint-Barthélemy</h1>
    <div class="sub">Palette Or / Bleu Roi / Rouge Impérial / Dark Gris — Max relief : {cfg["map"]["max_elevation_m"]} m</div>
    <canvas id="mapCanvas" width="880" height="440"></canvas>
    <div class="legend">
      <span><i class="dot" style="background:{theme["gold"]}"></i>Or (Crêtes &amp; Relief)</span>
      <span><i class="dot" style="background:{theme["royal_blue_bright"]}"></i>Bleu Roi (Littoral &amp; Baies)</span>
      <span><i class="dot" style="background:{theme["imperial_red_bright"]}"></i>Rouge Impérial (Repères GPS)</span>
      <span><i class="dot" style="background:{theme["volcanic_gray"]}"></i>Dark Gris (Massifs &amp; Versants)</span>
    </div>
  </div>
<script>
const zones = {markers_js};
const theme = {theme_js};
const canvas = document.getElementById("mapCanvas");
const ctx = canvas.getContext("2d");

// Fond océan Bleu Roi profond
const gradSea = ctx.createLinearGradient(0, 0, 0, canvas.height);
gradSea.addColorStop(0, theme.royal_blue);
gradSea.addColorStop(1, theme.background);
ctx.fillStyle = gradSea;
ctx.fillRect(0, 0, canvas.width, canvas.height);

// Courbes de relief stylisées (Dark Gris + Or)
const cx = canvas.width * 0.52;
const cy = canvas.height * 0.54;
for (let i = 5; i >= 1; i--) {{
  ctx.beginPath();
  ctx.ellipse(cx, cy, i * 68, i * 34, -0.18, 0, Math.PI * 2);
  ctx.fillStyle = i % 2 === 0 ? theme.dark_gray : theme.volcanic_gray;
  ctx.fill();
  ctx.lineWidth = i === 1 ? 2.2 : 1.1;
  ctx.strokeStyle = i <= 2 ? theme.gold : theme.royal_blue_bright;
  ctx.stroke();
}}

// Grille GPS légère
ctx.strokeStyle = "rgba(184, 192, 204, 0.14)";
ctx.lineWidth = 1;
for (let x = 80; x < canvas.width; x += 110) {{
  ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, canvas.height); ctx.stroke();
}}
for (let y = 60; y < canvas.height; y += 80) {{
  ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(canvas.width, y); ctx.stroke();
}}

// Placement des zones GPS
zones.forEach((z, idx) => {{
  const px = 210 + idx * 145;
  const py = 135 + ((idx * 67) % 190);
  ctx.beginPath();
  ctx.arc(px, py, 8, 0, Math.PI * 2);
  ctx.fillStyle = z.color;
  ctx.fill();
  ctx.lineWidth = 2;
  ctx.strokeStyle = theme.background;
  ctx.stroke();

  ctx.font = "12px system-ui, sans-serif";
  ctx.fillStyle = theme.light_text_subtle;
  ctx.fillText(`${{z.name}} (${{z.elevation_m}}m)`, px + 13, py + 4);
}});
</script>
</body>
</html>
"""

out_html.write_text(html, encoding="utf-8")
print(f"Aperçu généré : {out_html}")
