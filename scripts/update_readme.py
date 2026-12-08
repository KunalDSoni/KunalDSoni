#!/usr/bin/env python3
"""Refresh the auto-updated parts of README.md from the GitHub API.

Fills the block between <!-- SHIPPING:START --> and <!-- SHIPPING:END --> with the
public repos pushed most recently, and stamps the refresh date. Standard library only.
Uses GITHUB_TOKEN when set (the workflow provides it) to avoid rate limits.
"""
import datetime as dt
import json
import os
import re
import urllib.request
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "KunalDSoni")
README = Path(__file__).resolve().parent.parent / "README.md"
LIMIT = 6
# Never list these: the profile repo itself, client proposals, placeholders, template mirrors.
SKIP = {USER.lower(), "writeonk", "website", "wallet", "oring-india-proposal", "mbsventures.in",
        "wealthy", "phw", "brittman-demo", "mewad2"}
# Used when a repo has no description on GitHub yet. A GitHub description always wins.
FALLBACK = {
    "kunaldsoni.github.io": "My personal site: 12 years of fintech, and the Lab of products I built with AI.",
    "remittance": "Multi-corridor cross-border remittance platform: ledger, compliance and UX layer.",
    "spartan": "OpenSale: sales CRM with AI lead scoring, a RAG copilot and follow-up automation.",
    "aigrowth": "OpenGrowth AI: an AI SEO operator that turns a site audit into five business actions.",
    "selenium-llm-vector": "Chatbot tests that check answers for meaning using vector embeddings.",
    "playwright-framework": "Playwright Page Object Model framework with Allure reports.",
    "multibank-qa-labs": "Playwright framework for banking QA labs.",
    "dreamstudio": "MIRA: drag furniture into a live 3D room. React Three Fiber.",
    "studio": "Cinematic scroll homepage: a blueprint that builds itself into a 3D room.",
    "money2abroad": "Live FX and outward remittance for Indian travel agents.",
    "rapidloans": "Site for a banking correspondent bringing microloans to rural India.",
    "finwaveforex": "Site for an RBI-approved money changer. Next.js, Tailwind, shadcn/ui.",
    "milkapp": "Retailer app for a dairy ordering platform. Expo + React Native.",
    "pilot": "Car AI: Flutter app for an AI-powered car marketplace.",
    "planhappywealth": "Financial-wellness brand site that sells outcomes, not products.",
    "diligenceos-demo": "Multi-region site for a bookkeeping and accounting firm.",
    "igsef": "Website for Indo-Global Skills & Edu Foundation, built with Astro.",
    "modernharvest": "Kesar mango brand: Wix site scraped with Playwright, rebuilt as static HTML.",
    "cineman": "Cinematic website for a Gujarati film and branded-content studio.",
    "capitalplus": "Redesign for an IDFC FIRST Bank business correspondent.",
    "mewad": "Investor site for India's first industrial hotel chain. English and Hindi.",
    "brittman": "Site for a workforce, payroll and compliance partner across India.",
    "shreejimobile": "Franchise site for a Gujarat mobile retail chain.",
}


def api(path):
    req = urllib.request.Request(f"https://api.github.com{path}",
                                 headers={"Accept": "application/vnd.github+json",
                                          "User-Agent": "profile-readme-refresh"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def ago(iso):
    days = (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))).days
    if days <= 0:
        return "today"
    if days == 1:
        return "yesterday"
    if days < 30:
        return f"{days} days ago"
    months = days // 30
    return f"{months} month{'s' if months > 1 else ''} ago"


def shipping_block():
    if os.environ.get("REPOS_JSON"):  # offline testing
        repos = json.loads(Path(os.environ["REPOS_JSON"]).read_text())
    else:
        repos = api(f"/users/{USER}/repos?per_page=100&sort=pushed&type=owner")
    rows = []
    for r in repos:
        key = r["name"].lower()
        if r["fork"] or r["archived"] or key in SKIP:
            continue
        desc = r.get("description") or ""
        if len(desc) < 15:  # empty or placeholder like "demo"
            desc = FALLBACK.get(key, desc)
        if not desc:
            continue
        rows.append((r, desc))
    rows = rows[:LIMIT]
    out = ["| | Repo | What it is | Last push |", "| :-: | --- | --- | --- |"]
    for r, desc in rows:
        desc = desc.replace("|", "\\|")
        lang = r.get("language") or ""
        dot = {"TypeScript": "🟦", "JavaScript": "🟨", "HTML": "🟧", "CSS": "🟪", "Java": "🟫",
               "Dart": "🩵", "Python": "🟩"}.get(lang, "⬜")
        live = f" · [live ↗]({r['homepage']})" if r.get("homepage") else ""
        out.append(f"| {dot} | [**{r['name']}**]({r['html_url']}){live} | {desc} | {ago(r['pushed_at'])} |")
    return "\n".join(out)


def main():
    text = README.read_text()
    if "<!-- SHIPPING:START -->" in text:  # optional section; only filled when present
        block = shipping_block()
        text = re.sub(r"(<!-- SHIPPING:START -->\n).*?(\n<!-- SHIPPING:END -->)",
                      lambda m: m.group(1) + block + m.group(2), text, flags=re.S)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%d %b %Y, %H:%M UTC")
    text = re.sub(r"(<!-- UPDATED -->).*?(<!-- /UPDATED -->)",
                  lambda m: f"{m.group(1)}{stamp}{m.group(2)}", text)
    README.write_text(text)


if __name__ == "__main__":
    main()
