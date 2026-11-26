"""Gera ../og-image.jpg (1200x630). Uso: python3 assets-src/make_og.py"""
import pathlib, importlib.util
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
src = (HERE / "build.py").read_text(encoding="utf-8")
ns = {}; exec(src.split("def svg(")[0].split('CAR = "#B8601E"')[1].join(['CAR = "#B8601E"\n', '']) if False else 'CAR="#B8601E"\n' + src[src.index("def pata("):src.index("def svg(")], ns)
pata = ns["pata"]
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@800&family=Caveat:wght@700&family=Manrope:wght@700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#FFF7EE;color:#3A2414;font-family:Manrope;position:relative}}
.l{{position:absolute;left:70px;top:60px;bottom:60px;width:600px;display:flex;flex-direction:column}}
.logo{{display:flex;align-items:center;gap:16px}}.logo svg{{width:90px;height:90px}}
.logo b{{font:800 40px/0.95 "Baloo 2"}} .logo b span{{color:#B8601E}}
h1{{margin-top:auto;font:800 78px/0.95 "Baloo 2";max-width:600px}}
h1 em{{display:block;font:700 60px/1.1 Caveat;color:#F28A1E;font-style:normal}}
.chips{{display:flex;gap:12px;margin-top:26px}}
.c{{height:54px;padding:0 24px;border-radius:99px;display:inline-flex;align-items:center;font:700 21px Manrope}}
.c1{{background:#B8601E;color:#fff}}.c2{{border:2.5px solid #3A2414}}
.big{{position:absolute;right:70px;top:95px;width:440px;height:440px;border-radius:50%;background:#B8601E}}
.big svg{{position:absolute;inset:16%;width:68%;height:68%}}
</style></head><body>
<div class="l"><div class="logo"><svg viewBox="0 0 100 100">{pata()}</svg><b>LOUCOS<br><span>POR BICHOS</span></b></div>
<h1>Tudo para<br>quem você ama.<em>e com preço justo.</em></h1>
<div class="chips"><span class="c c1">4,9 no Google · 60 avaliações</span><span class="c c2">Mauá/SP</span></div></div>
<div class="big"><svg viewBox="0 0 100 100">{pata("#FFF7EE", "#B8601E", anel=False)}</svg></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=88); b.close()
print("og-image.jpg", (HERE.parent / "og-image.jpg").stat().st_size // 1024, "KB")
