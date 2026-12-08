#!/usr/bin/env python3
"""Génère les pages de candidature et les lettres PDF.
Usage (depuis la racine du repo) : python3 _outils/build.py
Données : _outils/candidatures.json (une entrée par entreprise, clé = slug de l'URL).
Sortie : candidature/<slug>/index.html et candidature/<slug>/<lettre_pdf>.
Les images partagées sont dans candidature/assets/ (photo, aperçus des CV, projets).
Ce dossier commence par _ : GitHub Pages (Jekyll) ne le publie pas."""
import html, os, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
PROJECTS = {
    "net": dict(img="reseau-dhcp.jpg", tag="Réseau · 2025", t="Infrastructure réseau et DHCP",
        d="Conception et déploiement d'un réseau avec postes clients, routeur et serveur DHCP : adressage IP dynamique, configuration des équipements et résolution d'incidents.",
        techs=["IP / DHCP", "Routeur", "Linux", "Diagnostic"]),
    "boot": dict(img="dual-boot.jpg", tag="Systèmes · 2025", t="Dual boot Debian / Windows",
        d="Installation et configuration d'un poste en dual boot : partitionnement, gestion des utilisateurs, rapport technique et soutenance.",
        techs=["Linux", "Debian", "Windows", "Partitionnement"]),
    "bdd": dict(img="bdd-cimetiere.jpg", tag="Base de données · Web · 2026", t="Gestion d'un cimetière communal",
        d="Application web complète sur une base PostgreSQL : modélisation MCD / MLD, requêtes SQL, authentification, rôles utilisateurs et statistiques.",
        techs=["PostgreSQL", "SQL", "MCD / MLD", "PHP"]),
    "old": dict(img="oldating.jpg", tag="Web · 2026", t="OLDating",
        d="Application web de rencontres amicales pour seniors, réalisée en équipe : profils, messagerie, événements et espace administrateur.",
        techs=["PHP", "HTML / CSS / JS", "Travail en équipe"]),
    "java": dict(img="sae-java.jpg", tag="Java · 2026", t="Jeu de gestion en JavaFX",
        d="Jeu de gestion en Java / JavaFX : ressources, événements aléatoires et personnages aux actions spécifiques, en programmation orientée objet.",
        techs=["Java", "JavaFX", "POO"]),
    "graph": dict(img="sae-graphes.jpg", tag="Python · 2026", t="Automates finis en Python",
        d="Algorithmes sur les automates finis : déterminisation, complémentation, produit d'automates et minimisation.",
        techs=["Python", "Automates", "Algorithmique"]),
}

LETTRE_FIN = "Je vous prie d'agréer, Madame, Monsieur, l'expression de mes salutations distinguées."

LETTRE_FIN = "Je vous prie d'agréer, Madame, Monsieur, l'expression de mes salutations distinguées."
COMPANIES = json.load(open(os.path.join(ROOT, "_outils", "candidatures.json"), encoding="utf-8"))

CSS = r"""
:root{--bg:#060A12;--ink:#E6EDF7;--acc:#38BDF8;--ink-2:rgba(230,237,247,.76);--ink-3:rgba(230,237,247,.48);
--line:rgba(230,237,247,.09);--line-2:rgba(230,237,247,.16);--acc-1:rgba(56,189,248,.10);--acc-2:rgba(56,189,248,.32);
--panel:rgba(10,16,28,.72);--sans:'Syne',system-ui,sans-serif;--mono:'DM Mono',ui-monospace,monospace;--pad:clamp(16px,3.4vw,40px);--maxw:1120px}
*,*::before,*::after{margin:0;padding:0;box-sizing:border-box}
html{background:var(--bg);scroll-behavior:smooth;scroll-padding-top:80px}
body{font-family:var(--sans);background:var(--bg);color:var(--ink-2);font-size:16px;line-height:1.7;overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}img{display:block;max-width:100%}
::selection{background:var(--acc);color:var(--bg)}
:focus-visible{outline:2px solid var(--acc);outline-offset:3px}
strong{color:var(--ink);font-weight:700}
svg.i{width:1.05em;height:1.05em;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;flex-shrink:0}
#net{position:fixed;inset:0;width:100%;height:100%;z-index:0}
.gridbg{position:fixed;inset:0;z-index:0;pointer-events:none;opacity:.5;background-image:linear-gradient(var(--line) 1px,transparent 1px),linear-gradient(90deg,var(--line) 1px,transparent 1px);background-size:64px 64px;mask-image:linear-gradient(180deg,#000,transparent 75%);-webkit-mask-image:linear-gradient(180deg,#000,transparent 75%)}
.vig{position:fixed;inset:0;z-index:0;pointer-events:none;background:radial-gradient(ellipse 80% 70% at 60% 30%,transparent 30%,rgba(6,10,18,.9) 100%)}
header,main,footer{position:relative;z-index:2}
.top{position:sticky;top:0;z-index:20;background:rgba(6,10,18,.75);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.top-in{max-width:var(--maxw);margin:0 auto;padding:0 var(--pad);height:60px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.logo{display:flex;align-items:center;gap:12px;color:var(--ink);font-weight:800}
.mk{width:30px;height:30px;border:1px solid var(--acc-2);display:grid;place-items:center;font-family:var(--mono);font-size:.7rem;color:var(--acc);position:relative}
.mk::after{content:'';position:absolute;right:-3px;top:-3px;width:6px;height:6px;border-radius:50%;background:var(--acc);box-shadow:0 0 10px var(--acc)}
.to{font-family:var(--mono);font-size:.72rem;letter-spacing:1.5px;text-transform:uppercase;color:var(--ink-3)}
.to b{color:var(--acc);font-weight:400}
.nav{display:flex;gap:4px}
.nav a{font-family:var(--mono);font-size:.72rem;letter-spacing:1.4px;text-transform:uppercase;color:var(--ink-3);padding:7px 11px;border:1px solid transparent;transition:.2s}
.nav a:hover{color:var(--ink);border-color:var(--line-2)}
section{padding:96px var(--pad)}
.wrap{max-width:var(--maxw);margin:0 auto}
.lbl{font-family:var(--mono);font-size:.72rem;letter-spacing:2.5px;text-transform:uppercase;color:var(--acc);margin-bottom:12px}
.lbl em{font-style:normal;color:var(--ink-3)}
h2{color:var(--ink);font-weight:800;font-size:clamp(1.6rem,3vw,2.3rem);line-height:1.15;letter-spacing:-.015em;margin-bottom:36px}
h2 .a{color:var(--acc)}
.brk{position:relative}
.brk::before,.brk::after{content:'';position:absolute;width:14px;height:14px;pointer-events:none}
.brk::before{top:-1px;left:-1px;border-top:1px solid var(--acc);border-left:1px solid var(--acc)}
.brk::after{bottom:-1px;right:-1px;border-bottom:1px solid var(--acc);border-right:1px solid var(--acc)}
.rv{opacity:0;transform:translateY(24px);transition:opacity .8s ease,transform .9s cubic-bezier(.2,.8,.2,1)}
.rv.in{opacity:1;transform:none}
/* hero */
#hero{padding-top:72px;padding-bottom:72px;min-height:calc(100svh - 60px);display:flex;align-items:center}
.hero{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:48px;align-items:center;width:100%}
.tag{display:inline-flex;align-items:center;gap:10px;font-family:var(--mono);font-size:.72rem;letter-spacing:1.5px;text-transform:uppercase;color:var(--acc);border:1px solid var(--acc-2);background:rgba(6,10,18,.6);padding:7px 13px;margin-bottom:26px}
.led{width:7px;height:7px;border-radius:50%;background:var(--acc);box-shadow:0 0 8px var(--acc);animation:blink 1.6s infinite}
@keyframes blink{50%{opacity:.25}}
.hero h1{color:var(--ink);font-weight:800;font-size:clamp(2.3rem,5.2vw,4.2rem);line-height:1.02;letter-spacing:-.03em;margin-bottom:18px}
.hero h1 .a{color:var(--acc)}
.term{font-family:var(--mono);font-size:.88rem;color:var(--ink-3);margin-bottom:26px;min-height:1.6em}
.term b{color:var(--acc);font-weight:400}
.term .c{display:inline-block;width:8px;height:1em;background:var(--acc);vertical-align:-2px;margin-left:2px;animation:blink 1s steps(1) infinite}
.facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border:1px solid var(--line-2);margin-bottom:30px;background:var(--panel)}
.facts div{padding:14px 16px;border-right:1px solid var(--line)}
.facts div:last-child{border-right:0}
.facts span{display:block;font-family:var(--mono);font-size:.66rem;letter-spacing:1.6px;text-transform:uppercase;color:var(--ink-3);margin-bottom:4px}
.facts b{color:var(--ink);font-weight:700;font-size:.95rem;line-height:1.35;display:block}
.btns{display:flex;flex-wrap:wrap;gap:10px}
.btn{display:inline-flex;align-items:center;gap:10px;font-family:var(--mono);font-size:.78rem;letter-spacing:1.2px;text-transform:uppercase;padding:13px 18px;border:1px solid var(--line-2);color:var(--ink);transition:.25s;background:rgba(6,10,18,.6)}
.btn:hover{border-color:var(--acc);color:var(--acc)}
.btn.p{background:var(--acc);border-color:var(--acc);color:var(--bg)}
.btn.p:hover{background:transparent;color:var(--acc)}
.id{border:1px solid var(--line-2);background:var(--panel);padding:22px}
.id-ph{aspect-ratio:1;overflow:hidden;margin-bottom:18px;border:1px solid var(--line);position:relative}
.id-ph img{width:100%;height:100%;object-fit:cover;filter:saturate(.85) contrast(1.05)}
.id-ph::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,transparent 60%,rgba(6,10,18,.55));pointer-events:none}
.id-n{color:var(--ink);font-weight:800;font-size:1.25rem;line-height:1.2}
.id-r{font-family:var(--mono);font-size:.76rem;color:var(--acc);letter-spacing:1px;margin:4px 0 14px}
.id ul{list-style:none;font-family:var(--mono);font-size:.78rem;color:var(--ink-2)}
.id li{display:flex;gap:10px;align-items:center;padding:7px 0;border-top:1px solid var(--line)}
.id li svg{color:var(--acc)}
/* match */
.match{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.m{border:1px solid var(--line-2);background:var(--panel);padding:24px}
.m-n{font-family:var(--mono);font-size:.7rem;color:var(--acc);letter-spacing:2px;margin-bottom:12px}
.m h3{color:var(--ink);font-size:1.12rem;font-weight:700;margin-bottom:12px;line-height:1.3}
.m p{font-size:.93rem}
.m .you{color:var(--ink-3);font-size:.86rem;margin-bottom:10px;padding-bottom:10px;border-bottom:1px dashed var(--line-2)}
.learn{margin-top:18px;border:1px dashed var(--acc-2);padding:16px 20px;font-size:.93rem;display:flex;gap:14px;align-items:flex-start;background:var(--acc-1)}
.learn svg{color:var(--acc);margin-top:5px}
/* lettre */
.letter{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:28px;align-items:start}
.paper{background:#F4F6FA;color:#1b2230;padding:clamp(24px,5vw,56px);font-size:1rem;line-height:1.75;box-shadow:0 30px 80px rgba(0,0,0,.45)}
.paper .hd{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;font-size:.86rem;color:#4a5568;margin-bottom:28px}
.paper .hd b{color:#1b2230}
.paper .ob{font-weight:700;margin-bottom:18px;color:#0b1220}
.paper p{margin-bottom:14px;text-align:justify;hyphens:auto}
.paper .sig{font-weight:700;margin-top:22px}
.side{position:sticky;top:84px;display:flex;flex-direction:column;gap:10px}
.side .btn{justify-content:center}
.side small{font-family:var(--mono);font-size:.72rem;color:var(--ink-3);line-height:1.6;margin-top:6px}
/* projets */
.pjs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.pj{border:1px solid var(--line-2);background:var(--panel);overflow:hidden;display:flex;flex-direction:column;transition:border-color .3s,transform .4s}
.pj:hover{border-color:var(--acc-2);transform:translateY(-4px)}
.pj-im{aspect-ratio:16/10;overflow:hidden;position:relative;border-bottom:1px solid var(--line)}
.pj-im img{width:100%;height:100%;object-fit:cover;transition:transform .8s}
.pj:hover .pj-im img{transform:scale(1.05)}
.pj-im span{position:absolute;left:12px;top:12px;font-family:var(--mono);font-size:.66rem;letter-spacing:1.5px;color:var(--acc);background:rgba(6,10,18,.8);border:1px solid var(--acc-2);padding:4px 8px}
.pj-b{padding:20px;display:flex;flex-direction:column;gap:10px;flex:1}
.pj-t{font-family:var(--mono);font-size:.7rem;letter-spacing:1.4px;text-transform:uppercase;color:var(--ink-3)}
.pj h3{color:var(--ink);font-size:1.1rem;line-height:1.3}
.pj p{font-size:.9rem}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto;padding-top:6px}
.chip{font-family:var(--mono);font-size:.68rem;color:var(--ink-2);border:1px solid var(--line-2);padding:3px 8px}
.more{margin-top:22px;font-family:var(--mono);font-size:.78rem;color:var(--ink-3)}
.more a{color:var(--acc);border-bottom:1px solid var(--acc-2)}
/* cv */
.cvw{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:28px;align-items:start}
.cvimg{border:1px solid var(--line-2);background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.45)}
/* contact */
.ct{border:1px solid var(--line-2);background:var(--panel);padding:clamp(24px,5vw,48px);display:grid;grid-template-columns:minmax(0,1fr) auto;gap:28px;align-items:center}
.ct h2{margin-bottom:10px}
.ct p{max-width:560px}
footer{padding:28px var(--pad) 40px;text-align:center;font-family:var(--mono);font-size:.72rem;color:var(--ink-3);letter-spacing:1px}
@media (max-width:900px){
 .hero,.letter,.cvw,.ct{grid-template-columns:1fr}
 .id{display:grid;grid-template-columns:96px 1fr;gap:0 16px;align-items:center}
 .id-ph{margin:0;grid-row:span 2}
 .id ul{grid-column:1/-1;margin-top:14px}
 .id-r{margin-bottom:0}
 .match,.pjs{grid-template-columns:1fr}
 .side{position:static;flex-direction:row;flex-wrap:wrap}
 .side .btn{flex:1 1 200px}
 .nav{display:none}
 #hero{min-height:0}
}
@media (max-width:520px){
 .facts{grid-template-columns:1fr}
 .facts div{border-right:0;border-bottom:1px solid var(--line)}
 .facts div:last-child{border-bottom:0}
 .to{display:none}
 section{padding:72px var(--pad)}
 .btn{width:100%;justify-content:center}
}
@media (prefers-reduced-motion:reduce){.rv{opacity:1;transform:none;transition:none}*{animation:none!important}}
"""

JS = r"""
(function(){
const c=document.getElementById('net'),x=c.getContext('2d');
const R=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w,h,dpr,N=[],mx=-999,my=-999;
function init(){dpr=Math.min(devicePixelRatio||1,2);w=c.width=innerWidth*dpr;h=c.height=innerHeight*dpr;
 const n=Math.round(Math.min(70,innerWidth*innerHeight/22000));N=[];
 for(let i=0;i<n;i++)N.push({x:Math.random()*w,y:Math.random()*h,vx:(Math.random()-.5)*.25*dpr,vy:(Math.random()-.5)*.25*dpr,p:Math.random()<.12});}
function draw(){x.clearRect(0,0,w,h);const L=150*dpr;
 for(let i=0;i<N.length;i++){const a=N[i];
  if(!R){a.x+=a.vx;a.y+=a.vy;if(a.x<0||a.x>w)a.vx*=-1;if(a.y<0||a.y>h)a.vy*=-1;}
  for(let j=i+1;j<N.length;j++){const b=N[j],dx=a.x-b.x,dy=a.y-b.y,d=Math.hypot(dx,dy);
   if(d<L){x.strokeStyle='rgba(56,189,248,'+(.16*(1-d/L))+')';x.lineWidth=dpr;x.beginPath();x.moveTo(a.x,a.y);x.lineTo(b.x,b.y);x.stroke();}}
  const dm=Math.hypot(a.x-mx,a.y-my);
  x.fillStyle=a.p||dm<120*dpr?'rgba(56,189,248,.9)':'rgba(230,237,247,.35)';
  x.beginPath();x.arc(a.x,a.y,(a.p?2.2:1.3)*dpr,0,7);x.fill();}
 if(!R)requestAnimationFrame(draw);}
addEventListener('resize',init);addEventListener('pointermove',e=>{mx=e.clientX*dpr;my=e.clientY*dpr});
init();draw();
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
const t=document.getElementById('typed');if(t){const s=t.dataset.t;if(R){t.textContent=s}else{let i=0;(function k(){t.textContent=s.slice(0,i++);if(i<=s.length)setTimeout(k,28)})()}}
})();
"""

ICON = {
 "dl": '<svg class="i" viewBox="0 0 24 24"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>',
 "doc": '<svg class="i" viewBox="0 0 24 24"><path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4M9 13h6M9 17h6"/></svg>',
 "mail": '<svg class="i" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14"/><path d="M3 7l9 6 9-6"/></svg>',
 "tel": '<svg class="i" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 "pin": '<svg class="i" viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>',
 "car": '<svg class="i" viewBox="0 0 24 24"><path d="M5 16V11l2-5h10l2 5v5M3 16h18v3H3zM7 19v2M17 19v2"/></svg>',
 "web": '<svg class="i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
 "arrow": '<svg class="i" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "spark": '<svg class="i" viewBox="0 0 24 24"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/></svg>',
}

def page(slug, c):
    A = "../assets/"
    cvpdf = f"../../cv-yasin-boukraa-{c['cv']}.pdf"
    cvimg = f"{A}cv-{c['cv']}.png"
    if os.path.exists(os.path.join(ROOT, "candidature", slug, f"cv-yasin-boukraa-{slug}.pdf")):
        cvpdf, cvimg = f"cv-yasin-boukraa-{slug}.pdf", "cv.png"  # CV adapté, généré par _outils/cv.py --slug
    match = "".join(f"""<div class="m brk rv"><div class="m-n">0{i+1} / 0{len(c['match'])}</div><h3>{E(t)}</h3>
<p class="you">{E(them)}</p><p>{E(me)}</p></div>""" for i, (t, them, me) in enumerate(c["match"]))
    pjs = ""
    for i, k in enumerate(c["projets"]):
        p = PROJECTS[k]
        pjs += f"""<article class="pj rv"><div class="pj-im"><img src="{A}projets/{p['img']}" alt="{E(p['t'])}" loading="lazy"><span>PRJ-0{i+1}</span></div>
<div class="pj-b"><div class="pj-t">{E(p['tag'])}</div><h3>{E(p['t'])}</h3><p>{E(p['d'])}</p>
<div class="chips">{''.join(f'<span class="chip">{E(x)}</span>' for x in p['techs'])}</div></div></article>"""
    paras = "".join(f"<p>{E(x)}</p>" for x in c["paras"])
    alt = c.get("type") == "alternance"
    duree = c.get("duree", "Alternance, 1 an (BUT3)" if alt else "2 mois minimum")
    periode = c.get("periode", "Septembre 2027 - août 2028" if alt else "Avril à fin août 2027")
    formation = c.get("formation", "BUT Informatique, 3e année en alternance" if alt else "BUT Informatique, 2e année")
    resume = f"{duree}, {periode[0].lower() + periode[1:]}"
    resume_d = E(resume) if alt or "duree" in c or "periode" in c else "2 mois minimum d'avril à fin août 2027"
    resume_og = E(resume) if alt or "duree" in c or "periode" in c else "2 mois minimum, d'avril à fin août 2027"
    mailto = f"mailto:yasin.boukraa0@gmail.com?subject={E(('Candidature alternance ' if alt else 'Candidature stage ') + c['name'])}"
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Yasin Boukraa · Candidature {E(c['name'])}</title>
<meta name="robots" content="noindex,nofollow">
<meta name="description" content="Candidature de Yasin Boukraa pour {E(c['name'])} : {E(c['poste'])}, {resume_d}.">
<meta property="og:title" content="Yasin Boukraa · Candidature {E(c['name'])}">
<meta property="og:description" content="{E(c['poste'])} · {resume_og}">
<meta property="og:image" content="https://saykito.github.io/Portfolio/og-image.png">
<meta name="theme-color" content="#060A12">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Syne:wght@500;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head>
<body>
<canvas id="net" aria-hidden="true"></canvas><div class="gridbg"></div><div class="vig"></div>
<header class="top"><div class="top-in">
<a class="logo" href="https://saykito.github.io/Portfolio/"><span class="mk">YB</span>Yasin Boukraa</a>
<nav class="nav"><a href="#lettre">Lettre</a><a href="#projets">Projets</a><a href="#cv">CV</a><a href="#contact">Contact</a></nav>
<span class="to">Pour <b>{E(c['name'])}</b></span>
</div></header>
<main>
<section id="hero"><div class="wrap hero">
<div>
<div class="tag rv"><span class="led"></span>Candidature · {E(c['name'])}</div>
<h1 class="rv">Bonjour <span class="a">{E(c.get('hello',c['name']))}</span>,<br>je m'appelle Yasin.</h1>
<p class="term rv">&gt; <b>poste</b> <span id="typed" data-t="{E(c['poste'].lower())} {E(c.get('chez','chez '+c['name']))}"></span><span class="c"></span></p>
<div class="facts rv">
<div><span>Durée</span><b>{E(duree)}</b></div>
<div><span>Période</span><b>{E(periode)}</b></div>
<div><span>Formation</span><b>{E(formation)}</b></div>
</div>
<div class="btns rv">
<a class="btn p" href="#lettre">{ICON['doc']}Lire ma lettre</a>
<a class="btn" href="{cvpdf}" download>{ICON['dl']}CV (PDF)</a>
<a class="btn" href="{E(c['lettre_pdf'])}" download>{ICON['dl']}Lettre (PDF)</a>
</div>
</div>
<aside class="id brk rv">
<div class="id-ph"><img src="{A}photo.jpg" alt="Photo de Yasin Boukraa"></div>
<div class="id-n">Yasin Boukraa</div>
<div class="id-r">IUT de Marne-la-Vallée · Univ. Gustave Eiffel</div>
<ul>
<li>{ICON['pin']}Paris</li>
<li>{ICON['car']}Permis B · véhiculé</li>
<li>{ICON['tel']}<a href="tel:+33769086812">07 69 08 68 12</a></li>
<li>{ICON['mail']}<a href="{mailto}">yasin.boukraa0@gmail.com</a></li>
</ul>
</aside>
</div></section>

<section id="pourquoi"><div class="wrap">
<div class="lbl rv">01 <em>/ Ce que je peux apporter</em></div>
<h2 class="rv">Ce que fait <span class="a">{E(c.get('ref',c['name']))}</span>, ce que je sais déjà faire.</h2>
<div class="match">{match}</div>
<div class="learn rv">{ICON['spark']}<p><strong>Ce que je viens apprendre :</strong> {E(c['apprendre'])}</p></div>
</div></section>

<section id="lettre"><div class="wrap">
<div class="lbl rv">02 <em>/ Lettre de motivation</em></div>
<h2 class="rv">Ma lettre pour <span class="a">{E(c.get('ref',c['name']))}</span>.</h2>
<div class="letter">
<article class="paper rv">
<div class="hd"><div><b>Yasin Boukraa</b><br>Paris · 07 69 08 68 12<br>yasin.boukraa0@gmail.com</div><div>{E(c.get('att',"À l'attention de "+c['name']))}<br>Locaux : {E(c['lieu'])}<br>Paris, le {E(c.get('date','14 octobre 2026'))}</div></div>
<p class="ob">Objet : {E(c['objet'])}</p>
<p>{E(c.get('salut','Madame, Monsieur'))},</p>{paras}<p>{E(LETTRE_FIN.replace('Madame, Monsieur', c.get('salut','Madame, Monsieur')))}</p><p class="sig">Yasin Boukraa</p>
</article>
<div class="side rv">
<a class="btn p" href="{E(c['lettre_pdf'])}" download>{ICON['dl']}Lettre en PDF</a>
<a class="btn" href="{cvpdf}" download>{ICON['dl']}CV en PDF</a>
<small>Les deux documents sont téléchargeables en PDF.</small>
</div>
</div>
</div></section>

<section id="projets"><div class="wrap">
<div class="lbl rv">03 <em>/ Projets choisis pour ce poste</em></div>
<h2 class="rv">Trois projets qui parlent <span class="a">du poste</span>.</h2>
<div class="pjs">{pjs}</div>
<p class="more rv">Tous mes projets sont sur <a href="https://saykito.github.io/Portfolio/">mon portfolio</a> et le code sur <a href="https://github.com/saykito">github.com/saykito</a>.</p>
</div></section>

<section id="cv"><div class="wrap">
<div class="lbl rv">04 <em>/ Curriculum vitae</em></div>
<h2 class="rv">Mon CV.</h2>
<div class="cvw">
<a class="cvimg rv" href="{cvpdf}" target="_blank" rel="noopener"><img src="{cvimg}" alt="CV de Yasin Boukraa" loading="lazy"></a>
<div class="side rv">
<a class="btn p" href="{cvpdf}" download>{ICON['dl']}Télécharger le CV</a>
<a class="btn" href="https://saykito.github.io/Portfolio/">{ICON['web']}Portfolio complet</a>
<a class="btn" href="https://linkedin.com/in/yasin-b-444716261" target="_blank" rel="noopener">{ICON['arrow']}LinkedIn</a>
</div>
</div>
</div></section>

<section id="contact"><div class="wrap">
<div class="ct brk rv">
<div><div class="lbl">05 <em>/ Contact</em></div><h2>On en parle ?</h2>
<p>Je suis disponible pour un entretien, dans vos locaux ({E(c['lieu'])}) ou en visio. Le plus simple : un mail ou un appel.</p></div>
<div class="btns" style="flex-direction:column">
<a class="btn p" href="{mailto}">{ICON['mail']}Écrire un mail</a>
<a class="btn" href="tel:+33769086812">{ICON['tel']}07 69 08 68 12</a>
</div>
</div>
</div></section>
</main>
<footer>Page préparée pour {E(c['name'])} · Yasin Boukraa · 2026</footer>
<script>{JS}</script>
</body></html>"""


LCSS = """@page{size:A4;margin:0}body{margin:0;font-family:'DejaVu Sans',Arial,sans-serif;font-size:10.5pt;line-height:1.55;color:#1a1a1a}
.p{padding:22mm 22mm}.me b{font-size:13pt}.me{margin-bottom:12mm}.dest{margin-left:auto;width:75mm;margin-bottom:8mm}.date{text-align:right;margin-bottom:8mm}
.obj{font-weight:bold;margin-bottom:6mm}p{margin:0 0 3.5mm;text-align:justify}.sig{margin-top:8mm;font-weight:bold}"""

def lettre_html(c):
    att = c.get("att", "À l'attention de " + c["name"])
    body = f"""<div class=p><div class=me><b>Yasin Boukraa</b><br>Paris<br>07 69 08 68 12<br>yasin.boukraa0@gmail.com<br>saykito.github.io/Portfolio</div>
<div class=dest>{E(att)}<br>{E(c['lieu'])}</div><div class=date>Paris, le {E(c.get('date','14 octobre 2026'))}</div>
<div class=obj>Objet : {E(c['objet'])}</div><p>{E(c.get('salut','Madame, Monsieur'))},</p>{''.join('<p>'+E(x)+'</p>' for x in c['paras'])}
<p>{E(LETTRE_FIN.replace('Madame, Monsieur', c.get('salut','Madame, Monsieur')))}</p><div class=sig>Yasin Boukraa</div></div>"""
    return f"<html><head><meta charset=utf-8><style>{LCSS}</style></head><body>{body}</body></html>"

if __name__ == "__main__":
    only = sys.argv[1:]
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page()
        for slug, c in COMPANIES.items():
            if only and slug not in only: continue
            d = os.path.join(ROOT, "candidature", slug); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(slug, c))
            pg.set_content(lettre_html(c)); pg.pdf(path=os.path.join(d, c["lettre_pdf"]), format="A4", print_background=True)
            h = pg.evaluate("document.body.scrollHeight")
            print("ok", slug, "(lettre sur 1 page)" if h < 1120 else "ATTENTION lettre trop longue")
        b.close()
