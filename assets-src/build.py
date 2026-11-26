"""Gera ../index.html, favicon.svg, robots.txt e sitemap.xml. Uso: python3 assets-src/build.py"""
import pathlib, json
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://loucosporbichos.vercel.app/"   # conferir depois do primeiro deploy
OG_VER = 1
PREVIEW = True
CAR = "#B8601E"

def pata(cor=CAR, fundo="#fff", anel=True):
    """Logo redesenhado: pata com cão e gato em negativo na almofada, dentro de um anel."""
    a = f'<circle cx="50" cy="50" r="46" fill="{fundo}"/><circle cx="50" cy="50" r="43" fill="none" stroke="{cor}" stroke-width="3.2"/>' if anel else ""
    return (a +
     f'<g fill="{cor}"><ellipse cx="24.5" cy="45" rx="7.6" ry="9.6" transform="rotate(-28 24.5 45)"/>'
     f'<ellipse cx="38" cy="30.5" rx="7.8" ry="10.6" transform="rotate(-10 38 30.5)"/>'
     f'<ellipse cx="58.5" cy="29" rx="7.8" ry="10.6" transform="rotate(10 58.5 29)"/>'
     f'<ellipse cx="74" cy="43.5" rx="7.6" ry="9.6" transform="rotate(28 74 43.5)"/>'
     f'<path d="M49.5 44c9 0 14.5 6.2 18.6 13.2 3 5.2 7.4 9.2 7.4 15.4 0 5.8-4.6 9.2-10.6 8.2-5.2-.9-9.6-2.8-15.4-2.8s-10.2 1.9-15.4 2.8c-6 1-10.6-2.4-10.6-8.2 0-6.2 4.4-10.2 7.4-15.4C35 50.2 40.5 44 49.5 44z"/></g>'
     f'<g fill="{fundo}"><path d="M38 76C37 70 38 65 41 62c2-3 5-5 8-5s5 2 6 4l3 2c1 1 .5 3-1 3l-2.5.5c-.5 2.5-2 4.5-4 5.5l-1 4z"/>'
     f'<path d="M53 76c-.5-4 .5-7 2.5-9l-.5-5.5 3 2.5c1.3-.6 2.7-.6 4 0l3-2.5-.5 5.5c2 2 3 5 2.5 9z"/></g>'
     f'<path d="M43.2 61.2c-2 3-2.2 6-1.2 9" stroke="{cor}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')

def svg(inner, attrs='viewBox="0 0 100 100" aria-hidden="true"'):
    return f'<svg {attrs}>{inner}</svg>'

def ic(path, vb="0 0 32 32"):
    return f'<svg viewBox="{vb}" aria-hidden="true">{path}</svg>'
I_ = {
 "I_RACAO": ic(f'<path d="M8 6h16l2 4v18H6V10z" fill="{CAR}"/><path d="M6 10h20" stroke="#fff" stroke-width="2"/><circle cx="16" cy="19" r="4" fill="#fff"/>'),
 "I_OSSO": ic(f'<path d="M9 13a3.5 3.5 0 1 1 3-5l8 8a3.5 3.5 0 1 1 5 3 3.5 3.5 0 1 1-3 5l-8-8a3.5 3.5 0 1 1-5-3z" fill="{CAR}"/>'),
 "I_BOLA": ic(f'<circle cx="16" cy="16" r="11" fill="{CAR}"/><path d="M6 12c6 2 14 2 20 0M6 20c6-2 14-2 20 0" stroke="#fff" stroke-width="2" fill="none"/>'),
 "I_GOTA": ic(f'<path d="M16 4C12 10 8 14 8 19a8 8 0 0 0 16 0c0-5-4-9-8-15z" fill="{CAR}"/><path d="M12 20a4 4 0 0 0 4 4" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/>'),
 "I_COLEIRA": ic(f'<circle cx="16" cy="16" r="10" fill="none" stroke="{CAR}" stroke-width="4"/><circle cx="16" cy="27" r="3.4" fill="{CAR}"/>'),
 "I_FONTE": ic(f'<path d="M5 20h22l-2 7H7z" fill="{CAR}"/><path d="M16 20V9c0-3 4-3 4 0" stroke="{CAR}" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M20 12c1 2 1 4 0 6" stroke="{CAR}" stroke-width="2" fill="none" stroke-linecap="round"/>'),
}
I = {
 "MARCA": svg(pata()),
 "MARCA_GRANDE": svg(pata("#FFF7EE", CAR, anel=False)),
 "TRILHA": "".join(f'<g transform="translate({x} {y}) rotate({r}) scale(.5)">{pata("#B8601E","none",False)}</g>' for x, y, r in ((20, 200, -20), (90, 150, -10), (150, 90, 0), (220, 40, 10))),
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PATA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><ellipse cx="6" cy="10" rx="2.2" ry="2.8"/><ellipse cx="10" cy="6" rx="2.2" ry="2.8"/><ellipse cx="14.5" cy="6" rx="2.2" ry="2.8"/><ellipse cx="18.5" cy="10" rx="2.2" ry="2.8"/><path d="M12 11c3 0 5 3 6 5.5.8 2-.6 3.5-2.6 3.2-1.2-.2-2-.7-3.4-.7s-2.2.5-3.4.7c-2 .3-3.4-1.2-2.6-3.2C7 14 9 11 12 11z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
 "I_CAO": ic('<path d="M7 9c0-3 3-5 9-5s9 2 9 5l3 6c.4 1-1 2-2 1l-2-2v8a6 6 0 0 1-6 6h-4a6 6 0 0 1-6-6v-8l-2 2c-1 1-2.4 0-2-1z" fill="currentColor"/>'),
 "I_GATO": ic('<path d="M6 4l6 6h8l6-6v14a10 10 0 0 1-20 0z" fill="currentColor"/>'),
 **I_,
}
st = 'M12 2l2.9 6.3 6.9.7-5.2 4.6 1.5 6.8L12 17l-6.1 3.4 1.5-6.8L2.2 9l6.9-.7z'
I["STAR1"] = f'<svg viewBox="0 0 24 24"><path d="{st}" fill="#F28A1E"/></svg>'
I["STARS"] = I["STAR1"] * 5
I["IC_JSON"] = json.dumps(I_)
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items(): t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, t[t.index("{{"):t.index("{{")+30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">' + pata() + '</svg>', encoding="utf-8")
(SITE_DIR / "logo.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">' + pata() + '</svg>', encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
