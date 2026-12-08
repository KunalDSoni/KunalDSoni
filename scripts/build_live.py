#!/usr/bin/env python3
"""Build the live data artwork from the GitHub API (run daily by the workflow).

  assets/allocation-{dark,light}.svg  "Portfolio allocation": code by language, styled
                                       like an investment allocation bar.
  assets/skyline.stl                  A 3D skyline of the last year of contributions.
                                       GitHub renders .stl files as interactive 3D models.
  assets/stats.json                   Raw numbers, for anyone curious.

Offline testing: LANGS_JSON=<file> CAL_JSON=<file> python3 scripts/build_live.py
"""
import json
import os
import urllib.request
from pathlib import Path

from build_svgs import MONO, SANS, THEMES
from update_readme import SKIP, USER, api

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
PALETTE = ["#3fe0a5", "#7aa2ff", "#ffb547", "#ff7a90", "#b48cff", "#4fd1e8", "#c9d36a", "#8b949e"]


def languages():
    if os.environ.get("LANGS_JSON"):
        return json.loads(Path(os.environ["LANGS_JSON"]).read_text())
    total = {}
    for r in api(f"/users/{USER}/repos?per_page=100&type=owner"):
        if r["fork"] or r["archived"] or r["name"].lower() in SKIP:
            continue
        for lang, n in api(f"/repos/{USER}/{r['name']}/languages").items():
            total[lang] = total.get(lang, 0) + n
    return total


def calendar():
    """Daily contribution counts for the last year (needs a token for GraphQL)."""
    if os.environ.get("CAL_JSON"):
        return json.loads(Path(os.environ["CAL_JSON"]).read_text())
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return None
    q = {"query": "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{"
                  "totalContributions weeks{contributionDays{contributionCount}}}}}}",
         "variables": {"u": USER}}
    req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps(q).encode(),
                                 headers={"Authorization": f"Bearer {token}", "User-Agent": "profile"})
    with urllib.request.urlopen(req, timeout=30) as r:
        cal = json.load(r)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return {"total": cal["totalContributions"],
            "weeks": [[d["contributionCount"] for d in w["contributionDays"]] for w in cal["weeks"]]}


def allocation_svg(t, langs):
    items = sorted(langs.items(), key=lambda kv: -kv[1])
    top, rest = items[:7], sum(v for _, v in items[7:])
    if rest:
        top.append(("Other", rest))
    total = sum(v for _, v in top) or 1
    x, bar, legend = 40.0, [], []
    for i, (name, v) in enumerate(top):
        w = 1120 * v / total
        col = PALETTE[i % len(PALETTE)]
        bar.append(f'<rect x="{x:.1f}" y="70" width="{max(w-2,1):.1f}" height="26" fill="{col}">'
                   f'<animate attributeName="width" from="0" to="{max(w-2,1):.1f}" dur="1.2s" '
                   f'begin="{i*0.12:.2f}s" fill="freeze"/></rect>')
        x += w
        col_x, row_y = 40 + (i % 4) * 280, 132 + (i // 4) * 30
        legend.append(f'<rect x="{col_x}" y="{row_y-10}" width="12" height="12" rx="3" fill="{col}"/>'
                      f'<text x="{col_x+20}" y="{row_y}" class="lg">{name}</text>'
                      f'<text x="{col_x+250}" y="{row_y}" text-anchor="end" class="pc">{100*v/total:.1f}%</text>')
    h = 132 + ((len(top) - 1) // 4) * 30 + 34
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-label="Code by language across my public repos">
<style>.h{{font:800 13px {MONO};fill:{t["mute"]};letter-spacing:2.5px}}.lg{{font:600 14px {SANS};fill:{t["ink"]}}}.pc{{font:600 13px {MONO};fill:{t["mute"]}}}</style>
<rect width="1200" height="{h}" rx="18" fill="{t["panel"]}"/><rect x=".5" y=".5" width="1199" height="{h-1}" rx="18" fill="none" stroke="{t["line"]}"/>
<text x="40" y="46" class="h">PORTFOLIO ALLOCATION · CODE BY LANGUAGE</text>
<text x="1160" y="46" text-anchor="end" class="h">REBALANCED DAILY</text>
<clipPath id="bar"><rect x="40" y="70" width="1120" height="26" rx="6"/></clipPath>
<g clip-path="url(#bar)">{"".join(bar)}</g>
{"".join(legend)}
</svg>'''


def box(x0, y0, z0, x1, y1, z1):
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
         (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    faces = [((0, 2, 1), (0, 0, -1)), ((0, 3, 2), (0, 0, -1)), ((4, 5, 6), (0, 0, 1)), ((4, 6, 7), (0, 0, 1)),
             ((0, 1, 5), (0, -1, 0)), ((0, 5, 4), (0, -1, 0)), ((2, 3, 7), (0, 1, 0)), ((2, 7, 6), (0, 1, 0)),
             ((1, 2, 6), (1, 0, 0)), ((1, 6, 5), (1, 0, 0)), ((0, 4, 7), (-1, 0, 0)), ((0, 7, 3), (-1, 0, 0))]
    out = []
    for (a, b, c), n in faces:
        out.append(f"facet normal {n[0]} {n[1]} {n[2]}\n outer loop\n" +
                   "".join(f"  vertex {v[i][0]:.2f} {v[i][1]:.2f} {v[i][2]:.2f}\n" for i in (a, b, c)) +
                   " endloop\nendfacet\n")
    return "".join(out)


def skyline_stl(cal):
    weeks = cal["weeks"]
    peak = max((c for w in weeks for c in w), default=1) or 1
    parts = [box(-2, -2, 0, len(weeks) * 2.2 + 2, 7 * 2.2 + 2, 1.5)]  # plinth
    for wi, week in enumerate(weeks):
        for di, c in enumerate(week):
            if c:
                h = 1.5 + 0.6 + 14 * (c / peak) ** 0.6
                parts.append(box(wi * 2.2, di * 2.2, 1.5, wi * 2.2 + 2, di * 2.2 + 2, h))
    return f"solid {USER}_skyline\n" + "".join(parts) + f"endsolid {USER}_skyline\n"


def main():
    OUT.mkdir(exist_ok=True)
    langs = languages()
    for name, t in THEMES.items():
        (OUT / f"allocation-{name}.svg").write_text(allocation_svg(t, langs))
    stats = {"languages": langs}
    try:
        cal = calendar()
    except Exception as e:  # never fail the whole refresh over the 3D skyline
        print("skyline skipped:", e)
        cal = None
    if cal:
        (OUT / "skyline.stl").write_text(skyline_stl(cal))
        stats["contributions_last_year"] = cal.get("total")
    (OUT / "stats.json").write_text(json.dumps(stats, indent=2) + "\n")
    print(json.dumps(stats)[:300])


if __name__ == "__main__":
    main()
