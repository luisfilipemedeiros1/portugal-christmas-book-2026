#!/usr/bin/env python3
"""Christmas in Portugal: a page-turning coffee-table book for Liana and Shelly.

    python3 build_book.py          -> index.html (open it, or serve the folder)
    python3 build_book.py --check  -> also prints the humanizer scan of all copy

Words live in content.py. Pictures are img/<key>.jpg, credited in credits.json
(fetch more with tools/commons.py). After the trip, drop photos into
memories/<chapter id>/ and rebuild: they fill the memory pages in file-name order.
"""
import html, json, math, pathlib, re, shutil, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import content as C

esc = html.escape
CREDITS = json.loads((HERE / "credits.json").read_text())
USED = []

def img(key, cls="fill"):
    if not (HERE / "img" / f"{key}.jpg").exists(): sys.exit(f"missing picture img/{key}.jpg")
    if key not in USED: USED.append(key)
    return f'<img class="{cls}" src="img/{key}.jpg" alt="" loading="lazy">'

def short_author(a):
    a = re.sub(r"\s+", " ", a or "").strip()
    if len(a) > 60 or "license" in a.lower(): a = a.split(".")[0][:60]
    return a

def credit(key):
    c = CREDITS.get(key, {})
    return f'Photo: {esc(short_author(c.get("author","")))}, {esc(c.get("license",""))}, Wikimedia Commons' if c else ""

def cap(text, key):
    return f'<div class="cap">{text}<span class="cr">{credit(key)}</span></div>'

def page(inner, cls="paper", num=True):
    return {"html": inner, "cls": cls, "num": num}

# ---------------------------------------------------------------- page kinds
def p_cover():
    return page(f'''{img(C.COVER_IMG)}<div class="veil"></div>
<div class="cover-t"><p class="label">{esc(C.DATES)}</p><h1>Christmas<br><i>in</i> Portugal</h1>
<p class="sub">{esc(C.COVER_SUB)}</p></div>
<div class="cover-b"><span>{esc(C.FOR)}</span><span>{esc(C.FROM)}</span></div>''', "img cover", False)

def p_back():
    return page(f'''{img(C.BACK_IMG)}<div class="veil"></div>
<div class="back-b"><h2>Até breve.</h2><p>Christmas in Portugal, {esc(C.DATES)}.<br>{esc(C.FOR)}, {esc(C.FROM.lower())}.</p></div>''', "img back", False)

def p_letter():
    ps = "".join(f"<p>{esc(t)}</p>" for t in C.DEDICATION)
    return page(f'<div class="tile-band" style="top:0"></div><div class="pg-pad letter">{ps}<p class="sig">Stephen and Luís</p></div>', "paper", False)

def p_full(key, text):
    return page(f'{img(key)}{cap(esc(text), key)}', "img", False)

def p_opener(ch):
    return page(f'''<div class="tile-band"></div><div class="op"><p class="op-day">{esc(ch["day"])}</p>
<div class="op-n">{esc(ch["n"])}</div><h2>{esc(ch["title"])}</h2><div class="rule"></div>
<p class="op-s">{esc(ch["intro"])}</p><p class="places">{esc(ch["places"])}</p></div>''', "dark opener", False)

def p_story(ch):
    body = "".join(f"<p>{t}</p>" for t in ch["story"])
    return page(f'''<div class="pg-pad story"><p class="label">The story</p><h3>{esc(ch["story_title"])}</h3>{body}</div>''')

def p_topimg(key, text, label, title, body_html):
    return page(f'''<div class="topimg">{img(key)}{cap(esc(text), key)}</div>
<div class="pg-pad under"><p class="label">{esc(label)}</p><h3>{esc(title)}</h3>{body_html}</div>''', "paper top")

def p_timeline(ch):
    rows = "".join(f'<div><b>{esc(y)}</b><span>{esc(t)}</span></div>' for y, t in ch["timeline"])
    return page(f'<div class="pg-pad"><p class="label">Timeline</p><h3>{esc(ch["title"])}, through the years</h3><div class="tl">{rows}</div></div>')

def p_facts(ch):
    cells = "".join(f'<div class="fact"><b>{esc(b)}</b><span>{esc(t)}</span></div>' for b, t in ch["facts"])
    return page(f'<div class="pg-pad"><p class="label">Did you know?</p><h3>Small facts, good stories</h3><div class="facts">{cells}</div></div>')

def p_pull(text, who):
    w = f'<p class="who">{esc(who)}</p>' if who else ""
    return page(f'<div class="pull"><div class="orn">✦</div><p>{esc(text)}</p>{w}</div><div class="tile-band"></div>', "paper pullp", False)

def p_filler():
    return page('<div class="orn">✦</div>', "paper filler", False)

def p_sources(ch):
    rows = "".join(f'<p><a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a></p>' for t, u in ch["sources"])
    return rows

# ---------------------------------------------------------------- second-pass page kinds
def inset(key, text, extra=""):
    return f'<div class="inset {extra}">{img(key, "")}<span>{esc(text)}</span></div>'

def p_spread(key, text):
    return [page(f'<div class="bleed L">{img(key, "")}</div>', "img bleedp", False),
            page(f'<div class="bleed R">{img(key, "")}</div>{cap(esc(text), key)}', "img bleedp", False)]

def p_hero(d):
    ins = d.get("insets", [])
    cls = "ins" + (" row" if d.get("row") else "") + (" two" if len(ins) == 2 else "")
    ih = f'<div class="{cls}">' + "".join(inset(k, t) for k, t in ins) + "</div>" if ins else ""
    lab = f'<p class="label">{esc(d["label"])}</p>' if d.get("label") else ""
    return page(f'{img(d["img"])}<div class="veil"></div>{ih}<div class="panel">{lab}<h3>{esc(d["title"])}</h3><p>{d["text"]}</p><span class="cr">{credit(d["img"])}</span></div>', "img hero", False)

def p_story2(d):
    body = "".join(f"<p>{t}</p>" for t in d["paras"])
    fl = inset(*d["inset"], extra="fl") if d.get("inset") else ""
    return page(f'<div class="topimg">{img(d["img"])}{cap(esc(d["cap"]), d["img"])}</div><div class="pg-pad under prose">{fl}<p class="label">{esc(d.get("label", "The story"))}</p><h3>{esc(d["title"])}</h3>{body}</div>', "paper story2")

def p_mosaic(d):
    items = "".join(inset(k, t) for k, t in d["items"])
    intro = f'<p class="mos-intro">{d["intro"]}</p>' if d.get("intro") else ""
    big = " big" if len(d["items"]) == 3 else ""
    return page(f'<div class="pg-pad"><p class="label">{esc(d.get("label", "Along the way"))}</p><h3>{esc(d["title"])}</h3>{intro}<div class="mosaic{big}">{items}</div></div>')

def p_qimg(d):
    w = f'<p class="who">{esc(d["who"])}</p>' if d.get("who") else ""
    return page(f'{img(d["img"])}<div class="veil"></div><div class="q"><div class="orn">✦</div><p>{esc(d["text"])}</p>{w}</div>', "img qimg", False)

def p_tl2(ch):
    rows = "".join(f'<div><b>{esc(y)}</b><span>{esc(t)}</span></div>' for y, t in ch["timeline"])
    return page(f'<div class="pg-pad tlp"><p class="label">Through the years</p><h3>{esc(ch.get("tl_title", ch["title"]))}</h3><div class="tl">{rows}</div></div>')

# ---------------------------------------------------------------- maps and diagrams
PT = [(42.15,-8.20),(41.95,-8.13),(41.82,-7.88),(41.87,-7.60),(41.98,-7.20),(41.95,-6.90),(41.97,-6.55),(41.67,-6.20),
      (41.57,-6.30),(41.30,-6.48),(41.03,-6.93),(40.90,-6.80),(40.45,-6.85),(40.25,-6.95),(40.02,-7.02),(39.66,-7.53),
      (39.45,-7.30),(39.03,-7.00),(38.88,-7.05),(38.70,-7.25),(38.42,-7.33),(38.20,-7.10),(37.98,-7.25),(37.55,-7.50),
      (37.18,-7.42),(37.10,-7.65),(37.01,-7.95),(37.08,-8.30),(37.10,-8.67),(37.02,-8.95),(37.30,-8.86),(37.75,-8.80),
      (37.95,-8.87),(38.15,-8.80),(38.45,-8.78),(38.48,-8.98),(38.42,-9.20),(38.68,-9.23),(38.70,-9.48),(38.78,-9.50),
      (39.00,-9.42),(39.35,-9.36),(39.60,-9.07),(40.00,-8.88),(40.50,-8.80),(40.90,-8.66),(41.20,-8.68),(41.50,-8.79),(41.87,-8.88)]

def route_map():
    lat0, lat1, lon0, lon1 = 36.8, 42.3, -10.0, -6.0
    W = 460; ky = 120; kx = ky * math.cos(math.radians(39.5))
    H = (lat1 - lat0) * ky; W = (lon1 - lon0) * kx
    xy = lambda la, lo: ((lo - lon0) * kx, (lat1 - la) * ky)
    land = " ".join(f"{x:.1f},{y:.1f}" for x, y in (xy(*p) for p in PT))
    pos = {s[0]: xy(s[1], s[2]) for s in C.STOPS}
    path = " ".join(f"{pos[n][0]:.1f},{pos[n][1]:.1f}" for n in C.ROUTE)
    g = []
    for name, la, lo, side, day in C.STOPS:
        x, y = xy(la, lo)
        a, dx = ("end", -11) if side == "l" else ("start", 11)
        g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#b3122e" stroke="#fff" stroke-width="2"/>'
                 f'<text x="{x+dx:.1f}" y="{y-1:.1f}" text-anchor="{a}" font-size="15" font-weight="700" fill="#0b2556">{esc(name)}</text>'
                 f'<text x="{x+dx:.1f}" y="{y+14:.1f}" text-anchor="{a}" font-size="11" fill="#56627a">{esc(day)}</text>')
    sp = xy(41.0, -6.6); sea = xy(39.6, -9.85)
    return f'''<svg viewBox="0 0 {W:.0f} {H:.0f}" xmlns="http://www.w3.org/2000/svg">
<rect width="{W:.0f}" height="{H:.0f}" fill="#e6eefb"/>
<polygon points="{land}" fill="#fbf1d6" stroke="#d9a521" stroke-width="1.5"/>
<text x="{sea[0]:.0f}" y="{sea[1]:.0f}" font-size="13" fill="#123f8a" font-style="italic" letter-spacing="3" transform="rotate(-90 {sea[0]:.0f} {sea[1]:.0f})">ATLANTIC OCEAN</text>
<text x="{sp[0]:.0f}" y="{sp[1]:.0f}" font-size="13" fill="#8a92a3" letter-spacing="3">SPAIN</text>
<polyline points="{path}" fill="none" stroke="#123f8a" stroke-width="2.5" stroke-dasharray="7 5" stroke-linejoin="round"/>
{''.join(g)}
</svg>'''

def p_map():
    return page(f'''<div class="pg-pad"><p class="label">The route</p><h3>Nine days, north and back</h3>
<div class="svgwrap" style="max-width:330px;margin:0 auto">{route_map()}</div>
<p class="fine">Schematic map. Lisbon to Porto is about 300 km by the A1, roughly three hours.</p></div>''')

def p_timeline900():
    half = math.ceil(len(C.TIMELINE_900) / 2)
    def col(rows): return '<div class="tl big">' + "".join(f'<div><b>{esc(y)}</b><span>{esc(t)}</span></div>' for y, t in rows) + "</div>"
    return [page(f'<div class="pg-pad"><p class="label">Portugal in 900 years</p><h3>From a county to a country</h3>{col(C.TIMELINE_900[:half])}</div>'),
            page(f'<div class="pg-pad"><p class="label">Portugal in 900 years</p><h3>Empire, earthquake, republic</h3>{col(C.TIMELINE_900[half:])}</div>')]

def well_svg():
    # Regaleira Initiation Well: nine landings, 27 m
    rows = []
    for i in range(9):
        y = 40 + i * 30; r = 90 - i * 4
        rows.append(f'<ellipse cx="160" cy="{y}" rx="{r}" ry="{r*0.18:.1f}" fill="none" stroke="#123f8a" stroke-width="2"/>'
                    f'<text x="{160+r+8}" y="{y+4}" font-size="10" fill="#56627a">{i+1}</text>')
    return f'''<svg viewBox="0 0 320 340" xmlns="http://www.w3.org/2000/svg">
<path d="M70 40 L120 280 M250 40 L200 280" stroke="#d9a521" stroke-width="1.5" stroke-dasharray="4 4"/>
{''.join(rows)}<text x="160" y="320" text-anchor="middle" font-size="12" fill="#0b2556" font-weight="700">27 m down, nine landings, a tunnel at the bottom</text></svg>'''

def bridge_svg():
    return '''<svg viewBox="0 0 400 170" xmlns="http://www.w3.org/2000/svg">
<rect x="0" y="130" width="400" height="40" fill="#e6eefb"/><text x="200" y="158" text-anchor="middle" font-size="11" fill="#123f8a" letter-spacing="2">DOURO</text>
<path d="M114 130 Q200 20 286 130" fill="none" stroke="#123f8a" stroke-width="5"/>
<line x1="40" y1="35" x2="360" y2="35" stroke="#0b2556" stroke-width="5"/><text x="200" y="27" text-anchor="middle" font-size="10.5" fill="#0b2556">upper deck, 45 m above the river (Metro and walkers)</text>
<line x1="60" y1="122" x2="340" y2="122" stroke="#b3122e" stroke-width="4"/><text x="200" y="116" text-anchor="middle" font-size="10.5" fill="#b3122e">lower deck (cars and walkers)</text>
<line x1="114" y1="140" x2="286" y2="140" stroke="#d9a521" stroke-width="1.5"/><text x="200" y="152" text-anchor="middle" font-size="10" fill="#8a6a10">arch span 172 m</text>
<line x1="150" y1="38" x2="150" y2="70" stroke="#123f8a"/><line x1="250" y1="38" x2="250" y2="70" stroke="#123f8a"/></svg>'''

def grid_svg():
    # Baixa Pombalina: a regular grid between the Rossio and the river
    cols = "".join(f'<line x1="{x}" y1="60" x2="{x}" y2="250" stroke="#123f8a" stroke-width="3"/>' for x in (90, 140, 190, 240, 290))
    rows = "".join(f'<line x1="70" y1="{y}" x2="310" y2="{y}" stroke="#123f8a" stroke-width="1.5"/>' for y in range(80, 250, 28))
    return f'''<svg viewBox="0 0 380 320" xmlns="http://www.w3.org/2000/svg">
<rect x="70" y="20" width="240" height="40" fill="#fbf1d6" stroke="#d9a521"/><text x="190" y="45" text-anchor="middle" font-size="12" fill="#0b2556" font-weight="700">Rossio</text>
{cols}{rows}
<rect x="60" y="250" width="260" height="34" fill="#fbf1d6" stroke="#d9a521"/><text x="190" y="272" text-anchor="middle" font-size="12" fill="#0b2556" font-weight="700">Praça do Comércio</text>
<rect x="0" y="290" width="380" height="30" fill="#e6eefb"/><text x="190" y="310" text-anchor="middle" font-size="11" fill="#123f8a" letter-spacing="2">RIVER TAGUS</text>
<text x="190" y="246" text-anchor="middle" font-size="10" fill="#b3122e">Rua Augusta</text></svg>'''

DIAGRAMS = {
    "04-sintra": ("How the Initiation Well works", "A staircase spirals down nine landings, like an upside-down tower. Visitors climb down into the dark and leave through tunnels toward a lake and a waterfall. It was never a well for water.", well_svg),
    "06-porto": ("The bridge with two decks", "The Dom Luís I Bridge carries traffic at two levels: the upper deck joins the hilltops of Porto and Gaia, the lower one joins the two riverbanks.", bridge_svg),
    "10-baixa-fado": ("The grid that replaced the ruins", "Pombal's planners threw out the medieval tangle of lanes and drew straight streets between the Rossio and the river, each named for a trade: Rua Augusta, Rua do Ouro (gold), Rua da Prata (silver), Rua dos Fanqueiros (cloth).", grid_svg),
}

def p_diagram(cid):
    t, txt, fn = DIAGRAMS[cid]
    mw = "300px" if cid == "04-sintra" else "100%"
    return page(f'<div class="pg-pad"><p class="label">A closer look</p><h3>{esc(t)}</h3><p>{esc(txt)}</p><div class="svgwrap" style="margin:16px auto 0;max-width:{mw}">{fn()}</div></div>')

# ---------------------------------------------------------------- memories
def mem_photos(cid):
    d = HERE / "memories" / cid
    if not d.exists(): return []
    out = HERE / "img" / "mem" / cid
    files = sorted(f for f in d.iterdir() if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".heic", ".webp"))
    res = []
    for f in files:
        out.mkdir(parents=True, exist_ok=True)
        dest = out / (f.stem + ".jpg")
        if not dest.exists() or dest.stat().st_mtime < f.stat().st_mtime:
            subprocess.run(["sips", "-s", "format", "jpeg", "-Z", "1600", str(f), "--out", str(dest)], capture_output=True)
        res.append(f"img/mem/{cid}/{dest.name}")
    return res

def p_memories(ch):
    photos = mem_photos(ch["id"])
    capf = HERE / "memories" / ch["id"] / "caption.txt"
    capt = capf.read_text().strip() if capf.exists() else ""
    pages, groups = [], [photos[i:i+3] for i in range(0, len(photos), 3)] or [[]]
    for gi, grp in enumerate(groups):
        slots = []
        for i in range(3):
            if i < len(grp): slots.append(f'<div class="mslot has slot{i}"><img src="{grp[i]}" alt=""></div>')
            else: slots.append(f'<div class="mslot slot{i}">Photo</div>')
        lines = f'<div class="lines"><div class="cap2">{esc(capt)}</div></div>' if (capt and gi == 0) else '<div class="lines"><div></div><div></div></div>'
        pages.append(page(f'''<div class="pg-pad"><p class="label">Our memories · {esc(ch["day"])}</p><h3>{esc(ch["title"])}</h3>
<div class="mem g3">{"".join(slots)}</div>{lines}</div>'''))
    return pages

# ---------------------------------------------------------------- assemble
def build_pages():
    P, toc = [], []
    def left():  # next page lands on a left-hand page (odd index)
        if len(P) % 2 == 0: P.append(p_filler())
    def right():
        if len(P) % 2 == 1: P.append(p_filler())
    P.append(p_cover())
    P.append(p_letter())
    P.append({"html": "TOC", "cls": "paper", "num": False})
    P.append(p_map())
    P.extend(p_timeline900())
    for kind, d in C.INTRO_PAGES:
        P.append(p_story2(d) if kind == "story" else p_hero(d) if kind == "hero" else p_mosaic(d))
    for ch in C.CHAPTERS:
        right()
        toc.append((ch["n"], ch["title"], ch["day"], len(P)))
        P.append(p_opener(ch))
        for kind, d in ch["pages"]:
            if kind == "spread": left(); P.extend(p_spread(*d))
            elif kind == "hero": P.append(p_hero(d))
            elif kind == "story": P.append(p_story2(d))
            elif kind == "mosaic": P.append(p_mosaic(d))
            elif kind == "qimg": P.append(p_qimg(d))
            elif kind == "quote": P.append(p_pull(*d))
            elif kind == "full": P.append(p_full(*d))
            elif kind == "timeline": P.append(p_tl2(ch))
            elif kind == "diagram": P.append(p_diagram(ch["id"]))
            else: sys.exit("unknown page kind " + kind)
    # memories section
    right()
    toc.append(("♥", "Our memories", "After the trip", len(P)))
    P.append(page(f'''<div class="tile-band"></div><div class="op"><p class="op-day">After the trip</p><div class="op-n">♥</div>
<h2>Our memories</h2><div class="rule"></div><p class="op-s">{esc(C.CLOSING[0])}</p></div>''', "dark opener", False))
    for ch in C.CHAPTERS: P.extend(p_memories(ch))
    # sources and credits
    toc.append(("i", "Sources and picture credits", "", len(P)))
    for i in range(0, len(C.CHAPTERS), 3):
        src = "".join(f'<h4>{esc(ch["n"])}. {esc(ch["title"])}</h4>{p_sources(ch)}' for ch in C.CHAPTERS[i:i+3])
        P.append(page(f'<div class="pg-pad srcl credits"><p class="label">Sources</p><h3>{"Where the facts come from" if i == 0 else "Sources, continued"}</h3>{src}</div>'))
    lines = []
    for k in USED + [k for k in ("lights",) if k not in USED]:
        c = CREDITS.get(k)
        if not c: continue
        lic = f'<a href="{esc(c.get("license_url") or c["page"])}" target="_blank" rel="noopener">{esc(c.get("license",""))}</a>'
        lines.append(f'<p><a href="{esc(c["page"])}" target="_blank" rel="noopener">{esc(c["title"].replace("File:",""))}</a>, {esc(short_author(c["author"]))}, {lic}</p>')
    per = 22
    for i in range(0, len(lines), per):
        P.append(page(f'<div class="pg-pad credits"><p class="label">Picture credits</p><h3>{"Photographs" if i == 0 else "Photographs, continued"}</h3>'
                      f'<p>Every photograph comes from Wikimedia Commons and is used under the license shown. The Battle of Buçaco print, the earthquake engraving and the Pombal portrait are historic works.</p>{"".join(lines[i:i+per])}</div>'))
    if len(P) % 2 == 0: P.append(p_filler())
    P.append(p_back())
    rows = "".join(f'<a class="toc" data-go="{i}"><span class="tn">{esc(n)}</span><span class="tt">{esc(t)}</span><span class="td">{esc(d)}</span><span class="tp">{i}</span></a>' for n, t, d, i in toc)
    for p in P:
        if p["html"] == "TOC":
            p["html"] = f'<div class="pg-pad"><p class="label">Contents</p><h3>Your week in Portugal</h3><div class="tocs">{rows}</div></div>'
    return P

def page_html(p, i):
    side = "R" if i % 2 == 0 else "L"
    num = f'<div class="pn">{i}</div>' if p.get("num", True) else ""
    return f'<div class="page {p["cls"]} {side}">{p["html"]}{num}</div>'

def all_copy():
    def strs(o):
        if isinstance(o, str): yield o
        elif isinstance(o, (list, tuple)):
            for x in o: yield from strs(x)
        elif isinstance(o, dict):
            for k, v in o.items():
                if k not in ("img", "id", "sources", "n"): yield from strs(v)
    keys = set(CREDITS)
    t = [C.COVER_SUB, *C.DEDICATION, *strs(C.INTRO_PAGES), *[x[1] for x in C.TIMELINE_900], *C.CLOSING]
    for ch in C.CHAPTERS: t += list(strs(ch))
    t += [v[1] for v in DIAGRAMS.values()]
    t = [x for x in t if x not in keys and x not in ("spread", "hero", "story", "mosaic", "qimg", "quote", "full", "timeline", "diagram")]
    return "\n\n".join(re.sub(r"<[^>]+>", "", s) for s in t)

def main():
    pages = build_pages()
    spread = [page_html(p, i) for i, p in enumerate(pages)]
    single = [[page_html(p, i), i] for i, p in enumerate(pages)]
    data = {"spread": spread, "single": single, "n": len(pages)}
    tpl = (HERE / "viewer.html").read_text()
    (HERE / "index.html").write_text(tpl.replace("BOOK_JSON", json.dumps(data)))
    text = all_copy()
    (HERE / "copy.txt").write_text(text)
    bad = [w for w in ("—", "–") if w in text]
    print(f"{len(pages)} pages, {len(USED)} pictures used, {len(C.CHAPTERS)} chapters; dashes found: {bad or 'none'}")
    if "--check" in sys.argv:
        subprocess.run([sys.executable, str(pathlib.Path.home() / ".claude/skills/humanizer/scripts/humanize_check.py"), str(HERE / "copy.txt")])

if __name__ == "__main__":
    main()
