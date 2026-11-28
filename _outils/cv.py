#!/usr/bin/env python3
"""Génère les CV de Yasin en PDF (même style que les CV d'origine : Archivo + IBM Plex Sans, photo, une colonne).

Usage (depuis la racine du dépôt) :
  python3 _outils/cv.py dev                  -> cv-yasin-boukraa-dev.pdf (+ aperçu candidature/assets/cv-dev.png)
  python3 _outils/cv.py dev dev-alternance   -> plusieurs catégories
  python3 _outils/cv.py --slug kincy         -> CV adapté à une candidature : candidature/<slug>/cv-yasin-boukraa-<slug>.pdf (+ cv.png)

Données : _outils/cv.json (contenu et catégories). Pour une candidature, l'entrée de _outils/candidatures.json donne
la catégorie dans "cv" et peut adapter le CV avec, au choix :
  "cv_titre"    : sous-titre (ex. « ... recherche un stage de développeur PHP chez Kincy »)
  "cv_accroche" : paragraphe d'accroche adapté à l'entreprise
  "cv_projets"  : liste ordonnée de clés de projets (voir cv.json)
Le CV doit tenir sur une page : le script le vérifie et s'arrête sinon."""
import base64, html, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
DATA = json.load(open(os.path.join(ROOT, "_outils", "cv.json"), encoding="utf-8"))
INTERDITS = ["active directory", "gpo", "microsoft 365", "sauvegarde", "firewall", "pare-feu", "pare feu"]

def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()

def fonts_css():
    d = os.path.join(ROOT, "_outils", "fonts")
    out = ""
    for fam, w, st, f in [("Archivo", 600, "normal", "archivo-latin-600-normal"), ("Archivo", 700, "normal", "archivo-latin-700-normal"),
                          ("Archivo", 800, "normal", "archivo-latin-800-normal"), ("Plex", 400, "normal", "ibm-plex-sans-latin-400-normal"),
                          ("Plex", 400, "italic", "ibm-plex-sans-latin-400-italic"), ("Plex", 500, "normal", "ibm-plex-sans-latin-500-normal"),
                          ("Plex", 600, "normal", "ibm-plex-sans-latin-600-normal")]:
        out += f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};src:url(data:font/woff2;base64,{b64(os.path.join(d, f + '.woff2'))}) format('woff2')}}"
    return out

CSS = """@page{size:A4;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Plex',Arial,sans-serif;font-size:9pt;line-height:1.45;color:#1d1d1f;width:210mm}
.p{padding:11mm 13mm 9mm}
.hd{display:flex;justify-content:space-between;gap:8mm;align-items:flex-start}
h1{font-family:'Archivo';font-weight:800;font-size:27pt;letter-spacing:-.5pt;line-height:1;margin-bottom:2.2mm}
.sub{font-weight:600;color:#1f9d55;font-size:10pt;margin-bottom:1.6mm}
.ct{color:#555;font-size:7.9pt;line-height:1.6}.ct span+span::before{content:" | ";color:#bbb}
.ph{width:27mm;height:31mm;object-fit:cover;border-radius:2.5mm;flex-shrink:0}
.acc{margin:5mm 0 1mm;font-size:9.1pt;color:#333}
h2{font-family:'Archivo';font-weight:700;font-size:10.5pt;margin:4.2mm 0 1.6mm;display:flex;align-items:center;gap:3mm}
h2::after{content:"";flex:1;border-top:.6pt solid #c9c9c9}
.it{margin-bottom:1.9mm}.r{display:flex;justify-content:space-between;gap:4mm}.r b{font-weight:600}
.r .dt{color:#555;white-space:nowrap;font-size:8pt}.tech{font-style:italic;color:#777}.x{color:#333}
table{border-collapse:collapse;width:100%}td{vertical-align:top;padding:.45mm 0}td.k{font-weight:600;width:31mm;padding-right:3mm}"""

def render(titre, accroche, projets, comp_keys, exp_key):
    D = DATA
    photo = b64(os.path.join(ROOT, "candidature", "assets", "photo.jpg"))
    form = "".join(f"<div class=it><div class=r><div><b>{E(f['t'])}</b>, {E(f['o'])}</div><div class=dt>{E(f['d'])}</div></div>"
                   + (f"<div class=x>{E(f['x'])}</div>" if f['x'] else "") + "</div>" for f in D["formation"])
    pj = ""
    for k in projets:
        p = D["projets"][k]
        pj += (f"<div class=it><div class=r><div><b>{E(p['t'])}</b> <span class=tech>{E(p['tech'])}</span></div>"
               f"<div class=dt>{E(p['d'])}</div></div><div class=x>{E(p['x'])}</div></div>")
    ex = D["experience"]
    exp = (f"<div class=it><div class=r><div><b>{E(ex['t'])}</b>, {E(ex['o'])}</div><div class=dt>{E(ex['d'])}</div></div>"
           f"<div class=x>{E(ex['x'].get(exp_key or 'defaut', ex['x']['defaut']))}</div></div>")
    comp = "".join(f"<tr><td class=k>{E(k)}</td><td>{E(D['competences'][k])}</td></tr>" for k in comp_keys)
    body = f"""<div class=p><div class=hd><div><h1>Yasin Boukraa</h1><div class=sub>{E(titre)}</div>
<div class=ct>{''.join('<span>'+E(x)+'</span>' for x in D['contact'])}</div>
<div class=ct>{''.join('<span>'+E(x)+'</span>' for x in D['liens'])}</div></div>
<img class=ph src="data:image/jpeg;base64,{photo}" alt=""></div>
<p class=acc>{E(accroche)}</p>
<h2>Formation</h2>{form}<h2>Projets</h2>{pj}<h2>Expérience</h2>{exp}<h2>Compétences</h2><table>{comp}</table></div>"""
    return f"<!doctype html><html lang=fr><head><meta charset=utf-8><style>{fonts_css()}{CSS}</style></head><body>{body}</body></html>"

def verifier(doc, nom):
    import re
    t = re.sub(r"<style>.*?</style>|<img[^>]*>|<[^>]+>", " ", doc, flags=re.S).lower()
    bad = [w for w in INTERDITS if w in t]
    if bad:
        sys.exit(f"ERREUR {nom} : terme interdit {bad}")

def produire(pg, doc, pdf, png):
    verifier(doc, pdf)
    pg.set_content(doc); pg.wait_for_timeout(150)
    h = pg.evaluate("document.body.scrollHeight")
    if h > 1122:
        sys.exit(f"ERREUR {pdf} : le CV dépasse une page ({h}px > 1122px), raccourcir l'accroche ou retirer un projet")
    pg.pdf(path=pdf, format="A4", print_background=True)
    pg.set_viewport_size({"width": 794, "height": 1123}); pg.screenshot(path=png, full_page=False)
    print("ok", os.path.relpath(pdf, ROOT), f"(1 page, {h}px)")

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 794, "height": 1123})
        if args[0] == "--slug":
            comp_all = json.load(open(os.path.join(ROOT, "_outils", "candidatures.json"), encoding="utf-8"))
            for slug in args[1:]:
                c = comp_all[slug]; cat = DATA["categories"][c["cv"]]
                doc = render(c.get("cv_titre", cat["titre"]), c.get("cv_accroche", cat["accroche"]),
                             c.get("cv_projets", cat["projets"]), cat["competences"], cat.get("experience"))
                d = os.path.join(ROOT, "candidature", slug); os.makedirs(d, exist_ok=True)
                produire(pg, doc, os.path.join(d, f"cv-yasin-boukraa-{slug}.pdf"), os.path.join(d, "cv.png"))
        else:
            for k in args:
                cat = DATA["categories"][k]
                doc = render(cat["titre"], cat["accroche"], cat["projets"], cat["competences"], cat.get("experience"))
                produire(pg, doc, os.path.join(ROOT, f"cv-yasin-boukraa-{k}.pdf"), os.path.join(ROOT, "candidature", "assets", f"cv-{k}.png"))
        b.close()
