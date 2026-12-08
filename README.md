<!--
  Hello, curious engineer. You opened the raw file, so here's the map:
    assets/*.svg            hand-built animated artwork (scripts/build_svgs.py), light + dark
    assets/allocation-*.svg rebuilt daily from the GitHub API (scripts/build_live.py)
    assets/skyline.stl      my last year of contributions as a 3D model, rebuilt daily
    "Shipping now"          rewritten every morning (scripts/update_readme.py)
  Everything runs from .github/workflows/refresh.yml. Say hi on LinkedIn: in/kunaldsoni
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg">
  <img alt="Kunal D Soni. Fintech product and engineering leader. Money moving from Abu Dhabi to the corridors I've built for." src="./assets/header-dark.svg" width="100%">
</picture>

<p align="center">
  <a href="https://kunaldsoni.github.io/"><img alt="Website" src="https://img.shields.io/badge/kunaldsoni.github.io-0d1117?style=for-the-badge&logo=githubpages&logoColor=3fe0a5"></a>
  <a href="https://www.linkedin.com/in/kunaldsoni/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0d1117?style=for-the-badge&logo=linkedin&logoColor=7aa2ff"></a>
  <a href="https://kunaldsoni.github.io/Kunal-D-Soni-CV.pdf"><img alt="CV" src="https://img.shields.io/badge/Download_CV-0d1117?style=for-the-badge&logo=readdotcv&logoColor=ffb547"></a>
</p>

<p align="center">
  <a href="#statement">Statement</a> ·
  <a href="#lab">The Lab</a> ·
  <a href="#shipping">Shipping now</a> ·
  <a href="#git-log">git log</a> ·
  <a href="#data">Live data</a> ·
  <a href="#toolbox">Toolbox</a> ·
  <a href="#hello">Say hello</a>
</p>

> [!NOTE]
> **Right now** I'm building cross-border remittance at [Astratech](https://astratech.ae/), the team behind [BOTIM](https://botim.me/) Money: UAE to 150+ countries, 1.5M+ transfers a month.

I started out writing code and test automation, and spent 12 years building payments, banking and edtech products from the first commit. Today my loop is **whiteboard → Jira → AI agents → live to customers**, with teams spread across four continents.

```jsonc
// POST /v1/transfers  ·  how I'd describe myself as an API call
{
  "from":      "Ahmedabad, India",
  "to":        "Abu Dhabi, UAE",
  "amount":    "12 years",
  "purpose":   "Build fintech that moves real money for real people",
  "corridors": ["Payments", "Remittance", "Payroll", "Merchant acquiring", "Business banking"],
  "fx_rate":   "idea → production",
  "fees":      0,
  "status":    "SETTLED ✓"
}
```

<a id="statement"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/ledger-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/ledger-light.svg">
  <img alt="Career statement: Astratech BOTIM 2025, $1.5B+ volume. Dopay 2022, 50K+ employees. Mintoak 2021, 5.1M+ merchants. Novo 2019, 250K+ businesses. Pedagogy 2014, 500K+ learners." src="./assets/ledger-dark.svg" width="100%">
</picture>

<details>
<summary><b>🧾 Open the line items</b> · what each one actually was</summary>
<br>

| | Company | What I worked on | Receipts |
| :-: | --- | --- | --- |
| 🇦🇪 | **[Astratech · BOTIM](https://astratech.ae/)** <br><sub>2025 → now · Abu Dhabi</sub> | Cross-border remittance inside BOTIM: corridors via MoneyGram, TerraPay, Mastercard and more; cohort pricing; payout automation, reconciliation and reversals across microservices; Send Now Pay Later. | 1.5M+ transfers / month · $1.5B+ volume · conversion **9.7% → 18.8%** · retention **51% → 63%** · 40% less manual work |
| 🇪🇬 | **[Dopay](https://dopay.com/)** <br><sub>2022 · Hub71, Abu Dhabi + Cairo</sub> | Payroll that brings cash-paid workers into banking: OCR-based KYC, Mastercard payroll cards, EarlyPay earned-wage access, 24/7 payouts. | 50,000+ employees · 5,000+ businesses · $31.5M raised |
| 🇮🇳 | **[Mintoak](https://mintoak.com/)** <br><sub>2021 · Mumbai</sub> | White-label merchant app run by HDFC Bank (SmartHub Vyapar), SBI and YES Bank: UPI, QR, POS, Soundbox, digital onboarding with KYC/AML. | 5.1M+ merchants in 19,000+ pin codes · 16M+ customers |
| 🇺🇸 | **[Novo](https://www.novo.co/)** <br><sub>2019 · New York</sub> | Business banking for US small businesses: ACH, wires, invoicing, reserves, payroll, web and mobile. | 250,000+ small businesses |
| 🎓 | **Pedagogy** <br><sub>2014 · Ahmedabad</sub> | Adaptive exam prep for JEE and NEET with books from 12 publishers. Acquired by Vedantu. | 500,000+ learners |

<sub>Figures are the products' own published numbers, as listed on [my site](https://kunaldsoni.github.io/).[^figures]</sub>

</details>

<details>
<summary><b>🧮 The math behind a live remittance quote</b> · what "rate and fees shown up front" means</summary>
<br>

The customer sees exactly what lands on the other side before paying:

```math
\text{payout} = \left(\text{amount} - \text{fee}\right) \times r_{\text{FX}} \times \left(1 - m_{\text{cohort}}\right)
```

where $r_{\text{FX}}$ is the live corridor rate and $m_{\text{cohort}}$ is the margin after cohort pricing rules (cashback, fee waivers, better FX for repeat senders). Getting $m_{\text{cohort}}$ right is how conversion went from **9.7%** to **18.8%**.

</details>

<details>
<summary><b>🧊 Spin it in 3D</b> · reach of each product, on a log scale</summary>
<br>

Left to right: Pedagogy, Novo, Mintoak, Dopay, BOTIM remittance. Drag to rotate.

```stl
solid reach
facet normal 0 0 -1
 outer loop
  vertex -3.00 -3.00 0.00
  vertex 41.00 9.00 0.00
  vertex 41.00 -3.00 0.00
 endloop
endfacet
facet normal 0 0 -1
 outer loop
  vertex -3.00 -3.00 0.00
  vertex -3.00 9.00 0.00
  vertex 41.00 9.00 0.00
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex -3.00 -3.00 1.50
  vertex 41.00 -3.00 1.50
  vertex 41.00 9.00 1.50
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex -3.00 -3.00 1.50
  vertex 41.00 9.00 1.50
  vertex -3.00 9.00 1.50
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex -3.00 -3.00 0.00
  vertex 41.00 -3.00 0.00
  vertex 41.00 -3.00 1.50
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex -3.00 -3.00 0.00
  vertex 41.00 -3.00 1.50
  vertex -3.00 -3.00 1.50
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 41.00 9.00 0.00
  vertex -3.00 9.00 0.00
  vertex -3.00 9.00 1.50
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 41.00 9.00 0.00
  vertex -3.00 9.00 1.50
  vertex 41.00 9.00 1.50
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 41.00 -3.00 0.00
  vertex 41.00 9.00 0.00
  vertex 41.00 9.00 1.50
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 41.00 -3.00 0.00
  vertex 41.00 9.00 1.50
  vertex 41.00 -3.00 1.50
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex -3.00 -3.00 0.00
  vertex -3.00 -3.00 1.50
  vertex -3.00 9.00 1.50
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex -3.00 -3.00 0.00
  vertex -3.00 9.00 1.50
  vertex -3.00 9.00 0.00
 endloop
endfacet
facet normal 0 0 -1
 outer loop
  vertex 0.00 0.00 1.50
  vertex 5.00 6.00 1.50
  vertex 5.00 0.00 1.50
 endloop
endfacet
facet normal 0 0 -1
 outer loop
  vertex 0.00 0.00 1.50
  vertex 0.00 6.00 1.50
  vertex 5.00 6.00 1.50
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex 0.00 0.00 14.69
  vertex 5.00 0.00 14.69
  vertex 5.00 6.00 14.69
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex 0.00 0.00 14.69
  vertex 5.00 6.00 14.69
  vertex 0.00 6.00 14.69
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex 0.00 0.00 1.50
  vertex 5.00 0.00 1.50
  vertex 5.00 0.00 14.69
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex 0.00 0.00 1.50
  vertex 5.00 0.00 14.69
  vertex 0.00 0.00 14.69
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 5.00 6.00 1.50
  vertex 0.00 6.00 1.50
  vertex 0.00 6.00 14.69
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 5.00 6.00 1.50
  vertex 0.00 6.00 14.69
  vertex 5.00 6.00 14.69
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 5.00 0.00 1.50
  vertex 5.00 6.00 1.50
  vertex 5.00 6.00 14.69
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 5.00 0.00 1.50
  vertex 5.00 6.00 14.69
  vertex 5.00 0.00 14.69
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex 0.00 0.00 1.50
  vertex 0.00 0.00 14.69
  vertex 0.00 6.00 14.69
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex 0.00 0.00 1.50
  vertex 0.00 6.00 14.69
  vertex 0.00 6.00 1.50
 endloop
endfacet
facet normal 0 0 -1
 outer loop
  vertex 8.00 0.00 1.50
  vertex 13.00 6.00 1.50
  vertex 13.00 0.00 1.50
 endloop
endfacet
facet normal 0 0 -1
 outer loop
  vertex 8.00 0.00 1.50
  vertex 8.00 6.00 1.50
  vertex 13.00 6.00 1.50
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex 8.00 0.00 12.89
  vertex 13.00 0.00 12.89
  vertex 13.00 6.00 12.89
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex 8.00 0.00 12.89
  vertex 13.00 6.00 12.89
  vertex 8.00 6.00 12.89
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex 8.00 0.00 1.50
  vertex 13.00 0.00 1.50
  vertex 13.00 0.00 12.89
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex 8.00 0.00 1.50
  vertex 13.00 0.00 12.89
  vertex 8.00 0.00 12.89
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 13.00 6.00 1.50
  vertex 8.00 6.00 1.50
  vertex 8.00 6.00 12.89
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 13.00 6.00 1.50
  vertex 8.00 6.00 12.89
  vertex 13.00 6.00 12.89
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 13.00 0.00 1.50
  vertex 13.00 6.00 1.50
  vertex 13.00 6.00 12.89
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 13.00 0.00 1.50
  vertex 13.00 6.00 12.89
  vertex 13.00 0.00 12.89
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex 8.00 0.00 1.50
  vertex 8.00 0.00 12.89
  vertex 8.00 6.00 12.89
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex 8.00 0.00 1.50
  vertex 8.00 6.00 12.89
  vertex 8.00 6.00 1.50
 endloop
endfacet
facet normal 0 0 -1
 outer loop
  vertex 16.00 0.00 1.50
  vertex 21.00 6.00 1.50
  vertex 21.00 0.00 1.50
 endloop
endfacet
facet normal 0 0 -1
 outer loop
  vertex 16.00 0.00 1.50
  vertex 16.00 6.00 1.50
  vertex 21.00 6.00 1.50
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex 16.00 0.00 20.75
  vertex 21.00 0.00 20.75
  vertex 21.00 6.00 20.75
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex 16.00 0.00 20.75
  vertex 21.00 6.00 20.75
  vertex 16.00 6.00 20.75
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex 16.00 0.00 1.50
  vertex 21.00 0.00 1.50
  vertex 21.00 0.00 20.75
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex 16.00 0.00 1.50
  vertex 21.00 0.00 20.75
  vertex 16.00 0.00 20.75
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 21.00 6.00 1.50
  vertex 16.00 6.00 1.50
  vertex 16.00 6.00 20.75
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 21.00 6.00 1.50
  vertex 16.00 6.00 20.75
  vertex 21.00 6.00 20.75
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 21.00 0.00 1.50
  vertex 21.00 6.00 1.50
  vertex 21.00 6.00 20.75
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 21.00 0.00 1.50
  vertex 21.00 6.00 20.75
  vertex 21.00 0.00 20.75
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex 16.00 0.00 1.50
  vertex 16.00 0.00 20.75
  vertex 16.00 6.00 20.75
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex 16.00 0.00 1.50
  vertex 16.00 6.00 20.75
  vertex 16.00 6.00 1.50
 endloop
endfacet
facet normal 0 0 -1
 outer loop
  vertex 24.00 0.00 1.50
  vertex 29.00 6.00 1.50
  vertex 29.00 0.00 1.50
 endloop
endfacet
facet normal 0 0 -1
 outer loop
  vertex 24.00 0.00 1.50
  vertex 24.00 6.00 1.50
  vertex 29.00 6.00 1.50
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex 24.00 0.00 8.69
  vertex 29.00 0.00 8.69
  vertex 29.00 6.00 8.69
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex 24.00 0.00 8.69
  vertex 29.00 6.00 8.69
  vertex 24.00 6.00 8.69
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex 24.00 0.00 1.50
  vertex 29.00 0.00 1.50
  vertex 29.00 0.00 8.69
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex 24.00 0.00 1.50
  vertex 29.00 0.00 8.69
  vertex 24.00 0.00 8.69
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 29.00 6.00 1.50
  vertex 24.00 6.00 1.50
  vertex 24.00 6.00 8.69
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 29.00 6.00 1.50
  vertex 24.00 6.00 8.69
  vertex 29.00 6.00 8.69
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 29.00 0.00 1.50
  vertex 29.00 6.00 1.50
  vertex 29.00 6.00 8.69
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 29.00 0.00 1.50
  vertex 29.00 6.00 8.69
  vertex 29.00 0.00 8.69
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex 24.00 0.00 1.50
  vertex 24.00 0.00 8.69
  vertex 24.00 6.00 8.69
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex 24.00 0.00 1.50
  vertex 24.00 6.00 8.69
  vertex 24.00 6.00 1.50
 endloop
endfacet
facet normal 0 0 -1
 outer loop
  vertex 32.00 0.00 1.50
  vertex 37.00 6.00 1.50
  vertex 37.00 0.00 1.50
 endloop
endfacet
facet normal 0 0 -1
 outer loop
  vertex 32.00 0.00 1.50
  vertex 32.00 6.00 1.50
  vertex 37.00 6.00 1.50
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex 32.00 0.00 12.49
  vertex 37.00 0.00 12.49
  vertex 37.00 6.00 12.49
 endloop
endfacet
facet normal 0 0 1
 outer loop
  vertex 32.00 0.00 12.49
  vertex 37.00 6.00 12.49
  vertex 32.00 6.00 12.49
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex 32.00 0.00 1.50
  vertex 37.00 0.00 1.50
  vertex 37.00 0.00 12.49
 endloop
endfacet
facet normal 0 -1 0
 outer loop
  vertex 32.00 0.00 1.50
  vertex 37.00 0.00 12.49
  vertex 32.00 0.00 12.49
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 37.00 6.00 1.50
  vertex 32.00 6.00 1.50
  vertex 32.00 6.00 12.49
 endloop
endfacet
facet normal 0 1 0
 outer loop
  vertex 37.00 6.00 1.50
  vertex 32.00 6.00 12.49
  vertex 37.00 6.00 12.49
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 37.00 0.00 1.50
  vertex 37.00 6.00 1.50
  vertex 37.00 6.00 12.49
 endloop
endfacet
facet normal 1 0 0
 outer loop
  vertex 37.00 0.00 1.50
  vertex 37.00 6.00 12.49
  vertex 37.00 0.00 12.49
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex 32.00 0.00 1.50
  vertex 32.00 0.00 12.49
  vertex 32.00 6.00 12.49
 endloop
endfacet
facet normal -1 0 0
 outer loop
  vertex 32.00 0.00 1.50
  vertex 32.00 6.00 12.49
  vertex 32.00 6.00 1.50
 endloop
endfacet
endsolid reach
```

</details>

<a id="lab"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/div-lab-dark.svg">
  <img alt="The Lab" src="./assets/div-lab-light.svg" width="100%">
</picture>

Products I took from idea to working software on my own, with AI agents as the team.

<table>
<tr>
<td width="33%" valign="top">

**[Atlas](https://www.open-atlas.xyz/)** ↗<br>
<sub>Product management</sub><br>
Sprints, roadmaps, customer insights, a wiki and a service desk on one self-hosted system of record. 165 capabilities.

</td>
<td width="33%" valign="top">

**[OpenSale](https://open-sale.com/)** ↗ · [code](https://github.com/KunalDSoni/Spartan)<br>
<sub>Sales CRM</sub><br>
Lead scoring with reasons, speed-to-lead routing, quotes and an approval-gated RAG copilot.

</td>
<td width="33%" valign="top">

**[Global Remittance](https://github.com/KunalDSoni/Remittance)**<br>
<sub>Fintech · architecture</sub><br>
Multi-corridor remittance blueprint and code: ledger, eventing, RBI / CBUAE / FATF / PCI DSS mapping.

</td>
</tr>
<tr>
<td valign="top">

**[Money2Abroad](https://money2abroad.com/)** ↗<br>
<sub>Fintech · FX</sub><br>
Live FX into 16 currencies and LRS-aware outward remittance for India's travel trade.

</td>
<td valign="top">

**[OpenGrowth AI](https://github.com/KunalDSoni/AIGrowth)**<br>
<sub>AI · marketing</sub><br>
An AI SEO operator that turns a site audit into five business actions, with the reasoning shown.

</td>
<td valign="top">

**[GovGPT test suite](https://github.com/KunalDSoni/Selenium-llm-vector)**<br>
<sub>AI · quality</sub><br>
Selenium plus vector embeddings to grade chatbot answers on meaning, not exact text.

</td>
</tr>
</table>

**Status board**

- [x] Atlas: live at [open-atlas.xyz](https://www.open-atlas.xyz/)
- [x] OpenSale: live at [open-sale.com](https://open-sale.com/)
- [x] Money2Abroad: live at [money2abroad.com](https://money2abroad.com/)
- [x] Rapid Loans: live at [rapidloans.ai](https://rapidloans.ai/)
- [x] DiligenceOS: live at [dosacc.com](https://dosacc.com/)

<a id="shipping"></a>

#### 🚀 Shipping now
<sub>Pulled from my public repos by a GitHub Action every morning.</sub>

<!-- SHIPPING:START -->
| | Repo | What it is | Last push |
| :-: | --- | --- | --- |
| 🟧 | [**KunalDSoni.github.io**](https://github.com/KunalDSoni/KunalDSoni.github.io) · [live ↗](https://kunaldsoni.github.io/) | My personal site: 12 years of fintech, and the Lab of products I built with AI. | today |
| 🟧 | [**Modernharvest**](https://github.com/KunalDSoni/Modernharvest) · [live ↗](https://modernharvest.in/) | Kesar mango brand: Wix site scraped with Playwright, rebuilt as static HTML. | 14 days ago |
| 🟪 | [**igsef**](https://github.com/KunalDSoni/igsef) | Website for Indo-Global Skills & Edu Foundation, built with Astro. | 15 days ago |
| 🟧 | [**rapidloans**](https://github.com/KunalDSoni/rapidloans) | Site for a banking correspondent bringing microloans to rural India. | 1 month ago |
| 🟦 | [**Spartan**](https://github.com/KunalDSoni/Spartan) | OpenSale: sales CRM with AI lead scoring, a RAG copilot and follow-up automation. | 3 months ago |
| 🟧 | [**diligenceos-demo**](https://github.com/KunalDSoni/diligenceos-demo) | DiligenceOS - Bookkeeping & Accounting Services Demo Website | 3 months ago |
<!-- SHIPPING:END -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/div-timeline-dark.svg">
  <img alt="git log" src="./assets/div-timeline-light.svg" width="100%">
</picture>

<a id="git-log"></a>

```mermaid
---
title: git log --graph --career
---
gitGraph
    commit id: "2008 Diploma"
    commit id: "2011 B.E. Computer Eng"
    branch edtech
    commit id: "2014 Pedagogy"
    commit id: "Acquired by Vedantu" type: HIGHLIGHT
    checkout main
    commit id: "2016 MBA (IT)"
    merge edtech
    branch fintech
    commit id: "2019 Novo · US"
    commit id: "2021 Mintoak · India"
    commit id: "2022 Dopay · MENA"
    commit id: "2025 Astratech · BOTIM" type: HIGHLIGHT
    checkout main
    merge fintech
    branch ai-lab
    commit id: "Atlas"
    commit id: "OpenSale"
    commit id: "Money2Abroad"
    checkout main
    merge ai-lab tag: "HEAD → now"
```

<details>
<summary><b>🌍 Where my teams were</b> · an interactive map with every corridor drawn from Abu Dhabi</summary>
<br>

```geojson
{
  "type": "FeatureCollection",
  "features": [
    {"type":"Feature","properties":{"title":"Abu Dhabi · home base","marker-color":"#3fe0a5","marker-symbol":"star"},"geometry":{"type":"Point","coordinates":[54.37,24.45]}},
    {"type":"Feature","properties":{"title":"Dubai","marker-color":"#3fe0a5"},"geometry":{"type":"Point","coordinates":[55.27,25.20]}},
    {"type":"Feature","properties":{"title":"Ahmedabad","marker-color":"#ffb547"},"geometry":{"type":"Point","coordinates":[72.57,23.02]}},
    {"type":"Feature","properties":{"title":"Mumbai","marker-color":"#ffb547"},"geometry":{"type":"Point","coordinates":[72.88,19.08]}},
    {"type":"Feature","properties":{"title":"New York","marker-color":"#7aa2ff"},"geometry":{"type":"Point","coordinates":[-74.01,40.71]}},
    {"type":"Feature","properties":{"title":"Miami","marker-color":"#7aa2ff"},"geometry":{"type":"Point","coordinates":[-80.19,25.76]}},
    {"type":"Feature","properties":{"title":"London","marker-color":"#7aa2ff"},"geometry":{"type":"Point","coordinates":[-0.13,51.51]}},
    {"type":"Feature","properties":{"title":"Spain","marker-color":"#7aa2ff"},"geometry":{"type":"Point","coordinates":[-3.70,40.42]}},
    {"type":"Feature","properties":{"title":"Saudi Arabia","marker-color":"#3fe0a5"},"geometry":{"type":"Point","coordinates":[46.68,24.71]}},
    {"type":"Feature","properties":{"title":"Ukraine","marker-color":"#7aa2ff"},"geometry":{"type":"Point","coordinates":[30.52,50.45]}},
    {"type":"Feature","properties":{"title":"Egypt","marker-color":"#3fe0a5"},"geometry":{"type":"Point","coordinates":[31.24,30.04]}},
    {"type":"Feature","properties":{"title":"China","marker-color":"#ffb547"},"geometry":{"type":"Point","coordinates":[121.47,31.23]}},
    {"type":"Feature","properties":{"title":"Corridors","stroke":"#3fe0a5","stroke-width":2,"stroke-opacity":0.7},"geometry":{"type":"MultiLineString","coordinates":[
      [[54.37,24.45],[72.57,23.02]],[[54.37,24.45],[72.88,19.08]],[[54.37,24.45],[-74.01,40.71]],[[54.37,24.45],[-80.19,25.76]],
      [[54.37,24.45],[-0.13,51.51]],[[54.37,24.45],[-3.70,40.42]],[[54.37,24.45],[46.68,24.71]],[[54.37,24.45],[30.52,50.45]],
      [[54.37,24.45],[31.24,30.04]],[[54.37,24.45],[121.47,31.23]]]}}
  ]
}
```

</details>

<a id="data"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/allocation-dark.svg">
  <img alt="Portfolio allocation: share of code by language across my public repos, rebuilt daily" src="./assets/allocation-light.svg" width="100%">
</picture>

<p align="center"><sub>🏙️ Want the last year in 3D? Open <a href="./assets/skyline.stl"><b>my contribution skyline</b></a>. GitHub renders it as a model you can spin.</sub></p>

<a id="toolbox"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/div-stack-dark.svg">
  <img alt="Toolbox" src="./assets/div-stack-light.svg" width="100%">
</picture>

| Area | Tools |
| --- | --- |
| **Product** | <kbd>Jira</kbd> <kbd>Confluence</kbd> <kbd>Mixpanel</kbd> <kbd>Amplitude</kbd> <kbd>Figma</kbd> <kbd>Notion</kbd> <kbd>Miro</kbd> |
| **Build** | <kbd>TypeScript</kbd> <kbd>Java</kbd> <kbd>Python</kbd> <kbd>Go</kbd> <kbd>Next.js</kbd> <kbd>React Native</kbd> <kbd>Flutter</kbd> <kbd>PostgreSQL</kbd> |
| **Ship** | <kbd>AWS</kbd> <kbd>Docker</kbd> <kbd>Kubernetes</kbd> <kbd>Terraform</kbd> <kbd>GitHub Actions</kbd> <kbd>Datadog</kbd> <kbd>Sentry</kbd> |
| **Quality** | <kbd>Playwright</kbd> <kbd>Selenium</kbd> <kbd>Appium</kbd> <kbd>Maestro</kbd> <kbd>Postman</kbd> <kbd>k6</kbd> <kbd>JMeter</kbd> <kbd>BrowserStack</kbd> |
| **AI** | <kbd>Claude Code</kbd> <kbd>Cursor</kbd> <kbd>Codex</kbd> <kbd>LangChain</kbd> <kbd>LlamaIndex</kbd> <kbd>RAG</kbd> <kbd>MCP</kbd> |
| **Money** | <kbd>UPI</kbd> <kbd>ACH</kbd> <kbd>SWIFT</kbd> <kbd>Cards</kbd> <kbd>KYC / AML</kbd> <kbd>Stripe</kbd> <kbd>Checkout.com</kbd> |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/KunalDSoni/KunalDSoni/output/snake-dark.svg">
  <img alt="My contribution graph being eaten by a snake" src="https://raw.githubusercontent.com/KunalDSoni/KunalDSoni/output/snake-light.svg" width="100%">
</picture>

<a id="hello"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/div-contact-dark.svg">
  <img alt="Say hello" src="./assets/div-contact-light.svg" width="100%">
</picture>

<p align="center">
  Talk to me about <b>payments, remittance, payroll</b> or <b>building products with AI agents</b>.<br>
  The fastest way is <a href="https://www.linkedin.com/in/kunaldsoni/">LinkedIn</a>.
</p>

> [!TIP]
> Browsing my repos? Press <kbd>.</kbd> on any of them to open the code in VS Code in your browser, or <kbd>t</kbd> to jump to any file.

<p align="center"><sub>This page rebuilds itself every morning · last refreshed <!-- UPDATED -->08 Dec 2026, 16:27 UTC<!-- /UPDATED --></sub></p>

[^figures]: Product metrics are as published by each company or on my site, and describe the products I worked on, not me alone.
