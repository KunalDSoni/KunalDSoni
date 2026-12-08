#!/usr/bin/env python3
"""Generate the profile's animated SVG artwork in dark and light themes.

Run:  python3 scripts/build_svgs.py
Writes assets/*-dark.svg and assets/*-light.svg. Pure standard library.
"""
from pathlib import Path
from xml.sax.saxutils import escape as esc

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", line="#30363d", ink="#e6edf3",
                 mute="#8b949e", a="#3fe0a5", b="#ffb547", c="#7aa2ff", glow="0.55"),
    "light": dict(bg="#ffffff", panel="#f6f8fa", line="#d0d7de", ink="#1f2328",
                  mute="#59636e", a="#0a8a5f", b="#c25e00", c="#3a5bd9", glow="0.25"),
}
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

# ---------------------------------------------------------------- header
HUB = ("ABU DHABI", 600, 170)
ROUTES = [  # label, x, y  (a stylised corridor map, not geography)
    ("LONDON", 470, 82), ("NEW YORK", 130, 110), ("MIAMI", 175, 205),
    ("SPAIN", 330, 150), ("CAIRO", 485, 205), ("UKRAINE", 560, 52),
    ("DUBAI", 700, 150), ("MUMBAI", 790, 205), ("AHMEDABAD", 760, 70),
    ("CHINA", 1040, 110),
]
TICKER = ("1.5M+ TRANSFERS / MONTH  ·  $1.5B+ PAYMENT VOLUME  ·  150+ COUNTRIES  ·  "
          "5.1M+ MERCHANTS ONBOARDED  ·  250K+ US SMALL BUSINESSES  ·  50K+ WORKERS PAID  ·  "
          "500K+ LEARNERS  ·  250+ PRODUCTION RELEASES  ·  ")


def header(t):
    hx, hy = HUB[1], HUB[2]
    dots = []
    for gx in range(20, 1200, 24):
        for gy in range(20, 270, 24):
            dots.append(f'<circle cx="{gx}" cy="{gy}" r="1.1"/>')
    arcs, movers, nodes = [], [], []
    for i, (name, x, y) in enumerate(ROUTES):
        mx, my = (hx + x) / 2, min(hy, y) - 70
        d = f"M{hx},{hy} Q{mx},{my} {x},{y}"
        col = t["a"] if i % 3 == 0 else (t["b"] if i % 3 == 1 else t["c"])
        dur = 2.6 + (i % 4) * 0.45
        arcs.append(f'<path id="r{i}" d="{d}" fill="none" stroke="{col}" stroke-opacity=".35" '
                    f'stroke-width="1.2" stroke-dasharray="3 5"/>')
        movers.append(
            f'<circle r="3.2" fill="{col}"><animateMotion dur="{dur}s" begin="{i*0.35}s" '
            f'repeatCount="indefinite" keyPoints="0;1" keyTimes="0;1" calcMode="spline" '
            f'keySplines=".45 0 .25 1"><mpath href="#r{i}" xlink:href="#r{i}"/></animateMotion>'
            f'<animate attributeName="opacity" values="0;1;1;0" dur="{dur}s" begin="{i*0.35}s" '
            f'repeatCount="indefinite"/></circle>')
        anchor = "end" if x < hx else "start"
        dx = -9 if x < hx else 9
        nodes.append(
            f'<circle cx="{x}" cy="{y}" r="3" fill="{t["bg"]}" stroke="{col}" stroke-width="1.6"/>'
            f'<text x="{x+dx}" y="{y+4}" text-anchor="{anchor}" class="city">{name}</text>')
    tick = esc(TICKER * 2)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="400" viewBox="0 0 1200 400" role="img" aria-labelledby="t d">
<title id="t">Kunal D Soni</title>
<desc id="d">Animated map of money moving from Abu Dhabi to the corridors Kunal has built for, with a ticker of product metrics.</desc>
<style>
.city{{font:600 10px {MONO};fill:{t["mute"]};letter-spacing:1.5px}}
.name{{font:800 54px {SANS};fill:{t["ink"]};letter-spacing:-1.5px}}
.role{{font:500 17px {SANS};fill:{t["mute"]}}}
.tag{{font:700 11px {MONO};letter-spacing:2px}}
.tick{{font:600 12px {MONO};fill:{t["ink"]};letter-spacing:1.5px}}
.pulse{{animation:p 2.4s ease-out infinite;transform-origin:{hx}px {hy}px}}
@keyframes p{{0%{{transform:scale(.6);opacity:.9}}100%{{transform:scale(3.2);opacity:0}}}}
.roll{{animation:roll 38s linear infinite}}
@keyframes roll{{from{{transform:translateX(0)}}to{{transform:translateX(-50%)}}}}
.blink{{animation:b 1.1s steps(1) infinite}}
@keyframes b{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.pulse,.roll,.blink{{animation:none}}}}
</style>
<rect width="1200" height="400" rx="18" fill="{t["bg"]}"/>
<rect x=".5" y=".5" width="1199" height="399" rx="18" fill="none" stroke="{t["line"]}"/>
<g fill="{t["line"]}">{"".join(dots)}</g>
{"".join(arcs)}
<circle class="pulse" cx="{hx}" cy="{hy}" r="9" fill="none" stroke="{t["a"]}" stroke-width="2"/>
{"".join(movers)}
{"".join(nodes)}
<circle cx="{hx}" cy="{hy}" r="6" fill="{t["a"]}"/>
<text x="{hx}" y="{hy+24}" text-anchor="middle" class="tag" fill="{t["a"]}">ABU DHABI · HQ</text>
<rect x="0" y="262" width="1200" height="138" fill="{t["bg"]}" fill-opacity=".92"/>
<text x="40" y="333" class="name">Kunal D Soni</text>
<g transform="translate(870 299)">
<rect width="290" height="30" rx="15" fill="{t["panel"]}" stroke="{t["line"]}"/>
<circle class="blink" cx="20" cy="15" r="5" fill="{t["a"]}"/>
<text x="34" y="19.5" class="tag" fill="{t["ink"]}">OPEN TO NEW OPPORTUNITIES</text>
</g>
<clipPath id="c"><rect x="0" y="366" width="1200" height="34"/></clipPath>
<g clip-path="url(#c)">
<rect x="0" y="366" width="1200" height="34" fill="{t["panel"]}"/>
<line x1="0" x2="1200" y1="366.5" y2="366.5" stroke="{t["line"]}"/>
<g class="roll"><text x="20" y="388" class="tick">{tick}</text></g>
</g>
</svg>'''

# ---------------------------------------------------------------- ledger
ROWS = [  # year, place, counterparty, memo, (detail lines), figure, unit, chips
    ("2025", "Abu Dhabi", "ASTRATECH · BOTIM", "Cross-border remittance inside BOTIM, UAE to 150+ countries",
     ("Corridors via MoneyGram, TerraPay, Mastercard, Instant Cash and Fawry; cohort pricing;",
      "payout automation, reconciliation and reversals across microservices; Send Now Pay Later."),
     "$1.5B+", "volume", ("1.5M+ transfers / month", "Conversion 9.7% → 18.8%", "Retention 51% → 63%", "40% less manual work")),
    ("2022", "Abu Dhabi · Cairo", "DOPAY", "Digital payroll and cards for cash-paid workers across MENA",
     ("OCR-based KYC onboarding with just a national ID, Mastercard payroll cards,",
      "EarlyPay earned-wage access and 24/7 payouts. A Hub71 fintech, $31.5M raised."),
     "50K+", "employees", ("5,000+ businesses", "Central Bank of Egypt regulated", "PCI DSS")),
    ("2021", "Mumbai", "MINTOAK", "White-label merchant payments app for India's biggest banks",
     ("Runs as HDFC Bank SmartHub Vyapar, and for SBI and YES Bank: UPI, QR, POS and",
      "Soundbox payments, plus digital merchant onboarding with KYC and AML checks."),
     "5.1M+", "merchants", ("16M+ customers", "19,000+ pin codes", "Backed by HDFC Bank and PayPal Ventures")),
    ("2019", "New York", "NOVO", "Business banking for US small businesses",
     ("ACH and wires, invoicing, reserves, payroll and credit in one account,",
      "across web, iOS and Android."),
     "250K+", "businesses", ("Web + mobile", "QuickBooks integration")),
    ("2014", "Ahmedabad", "PEDAGOGY", "Adaptive exam prep for India's JEE and NEET students",
     ("Exam-prep books from 12 publishers in one app, with adaptive practice,",
      "custom tests and flashcards."),
     "500K+", "learners", ("Acquired by Vedantu", "$400K seed")),
]
ROW_H = 150


def ledger(t):
    rows = []
    for i, (yr, place, cp, memo, details, fig, unit, chips) in enumerate(ROWS):
        y = 104 + i * ROW_H
        chip_svg, cx = [], 150
        for c in chips:
            w = len(c) * 7.4 + 22
            chip_svg.append(f'<rect x="{cx:.0f}" y="{y+86}" width="{w:.0f}" height="24" rx="12" fill="{t["bg"]}" stroke="{t["line"]}"/>'
                            f'<text x="{cx + w/2:.0f}" y="{y+102}" text-anchor="middle" class="chip">{esc(c)}</text>')
            cx += w + 8
        rows.append(f'''<g>
<text x="40" y="{y+18}" class="yr">{yr}</text>
<text x="40" y="{y+38}" class="place">{esc(place)}</text>
<text x="150" y="{y+18}" class="cp">{esc(cp)}</text>
<text x="150" y="{y+40}" class="memo">{esc(memo)}</text>
<text x="150" y="{y+60}" class="det">{esc(details[0])}</text>
<text x="150" y="{y+77}" class="det">{esc(details[1])}</text>
{"".join(chip_svg)}
<text x="1160" y="{y+30}" text-anchor="end" class="fig">{fig}</text>
<text x="1160" y="{y+50}" text-anchor="end" class="unit">{unit}</text>
<g transform="translate(1068 {y+60})"><g class="pill" style="animation-delay:{0.25 + i*0.35:.2f}s"><rect width="92" height="24" rx="12" fill="{t["a"]}" fill-opacity=".14" stroke="{t["a"]}" stroke-opacity=".55"/>
<text x="46" y="16.5" text-anchor="middle" class="ok">✓ SETTLED</text></g></g>
<line x1="40" x2="1160" y1="{y+ROW_H-18}" y2="{y+ROW_H-18}" stroke="{t["line"]}" stroke-dasharray="2 4"/>
</g>''')
    foot = 104 + len(ROWS) * ROW_H
    h = foot + 70
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-labelledby="t d">
<title id="t">Career statement</title>
<desc id="d">Career shown as a detailed settled statement: Astratech BOTIM 2025, Dopay 2022, Mintoak 2021, Novo 2019 and Pedagogy 2014, with what was built and the scale of each product.</desc>
<style>
.h{{font:800 13px {MONO};fill:{t["mute"]};letter-spacing:2.5px}}
.yr{{font:800 16px {MONO};fill:{t["ink"]}}}
.place{{font:500 12px {SANS};fill:{t["mute"]}}}
.cp{{font:800 18px {SANS};fill:{t["ink"]};letter-spacing:.5px}}
.memo{{font:600 15px {SANS};fill:{t["ink"]}}}
.det{{font:400 13.5px {SANS};fill:{t["mute"]}}}
.chip{{font:600 11.5px {MONO};fill:{t["ink"]}}}
.fig{{font:800 32px {SANS};fill:{t["ink"]};letter-spacing:-.5px}}
.unit{{font:600 13px {MONO};fill:{t["mute"]}}}
.ok{{font:700 11px {MONO};fill:{t["a"]};letter-spacing:1px}}
.tot{{font:800 15px {MONO};fill:{t["ink"]};letter-spacing:1.5px}}
.pill{{animation:pop 4s ease-in-out infinite}}
@keyframes pop{{0%,70%,100%{{opacity:1}}80%{{opacity:.35}}}}
.scan{{animation:scan 6s ease-in-out infinite}}
@keyframes scan{{0%{{transform:translateY(0);opacity:0}}10%{{opacity:{t["glow"]}}}90%{{opacity:{t["glow"]}}}100%{{transform:translateY({foot-100}px);opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.pill{{animation:none}}.scan{{display:none}}}}
</style>
<rect width="1200" height="{h}" rx="18" fill="{t["panel"]}"/>
<rect x=".5" y=".5" width="1199" height="{h-1}" rx="18" fill="none" stroke="{t["line"]}"/>
<text x="40" y="48" class="h">STATEMENT OF WORK · 2014 → TODAY</text>
<text x="1160" y="48" text-anchor="end" class="h">ACCOUNT · KUNALDSONI</text>
<line x1="40" x2="1160" y1="68" y2="68" stroke="{t["ink"]}" stroke-width="1.5"/>
<rect class="scan" x="40" y="80" width="1120" height="2" fill="{t["a"]}"/>
{"".join(rows)}
<line x1="40" x2="1160" y1="{foot-8}" y2="{foot-8}" stroke="{t["ink"]}" stroke-width="1.5"/>
<line x1="40" x2="1160" y1="{foot-4}" y2="{foot-4}" stroke="{t["ink"]}" stroke-width="1.5"/>
<text x="40" y="{foot+36}" class="tot">CLOSING BALANCE</text>
<text x="1160" y="{foot+36}" text-anchor="end" class="tot"><tspan fill="{t["a"]}">12 YRS</tspan> · <tspan fill="{t["b"]}">4 FINTECHS + 1 EDTECH</tspan> · <tspan fill="{t["c"]}">250+ RELEASES</tspan> · 4 CONTINENTS</text>
</svg>'''

# ---------------------------------------------------------------- divider
def divider(t, label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="44" viewBox="0 0 1200 44" role="img" aria-label="{esc(label)}">
<style>.l{{font:800 12px {MONO};fill:{t["mute"]};letter-spacing:3px}}
.m{{animation:m 3s linear infinite}}@keyframes m{{from{{transform:translateX(-80px)}}to{{transform:translateX(1280px)}}}}
@media (prefers-reduced-motion:reduce){{.m{{display:none}}}}</style>
<line x1="0" x2="1200" y1="22" y2="22" stroke="{t["line"]}"/>
<rect class="m" x="0" y="21" width="80" height="2" fill="{t["a"]}"/>
<rect x="{600-len(label)*5.6-18}" y="9" width="{len(label)*11.2+36}" height="26" rx="13" fill="{t["bg"]}" stroke="{t["line"]}"/>
<text x="600" y="26.5" text-anchor="middle" class="l">{esc(label)}</text>
</svg>'''

DIVIDERS = {"lab": "THE LAB", "stack": "TOOLBOX", "timeline": "GIT LOG", "contact": "SAY HELLO"}


def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        (OUT / f"header-{name}.svg").write_text(header(t))
        (OUT / f"ledger-{name}.svg").write_text(ledger(t))
        for key, label in DIVIDERS.items():
            (OUT / f"div-{key}-{name}.svg").write_text(divider(t, label))
    print("wrote", len(list(OUT.glob('*.svg'))), "svgs")


if __name__ == "__main__":
    main()
