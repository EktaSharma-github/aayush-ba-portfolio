# Aayush Bhasker – Business Analyst Portfolio

### ▶ Live site: https://aayush-ba-portfolio.aayush-bhasker.workers.dev/

An interactive portfolio showing business analysis in the power & energy domain, AI-assisted automation, and earlier e-commerce and QA work.

- **teamsphere.html** – TeamSphere, the HR SaaS founded by Aayush: product showcase, role access, pricing and payroll calculators, architecture and tests
- **energy.html** – Energy Portfolio Management: merit order despatch simulator (URS, technical minimum, LL/UL price band, RE curtailment rules) across 96 blocks, BRD-style requirements, exchange timelines
- **automation.html** – Schedule validation automation (2 h → 5 min) and AI in the BA workflow; code in `tools/`
- **samast.html** – SAMAST for an SLDC: module chain, open access portal workflow, DSM settlement calculator (engine adapted from dsm-2024-settlement-engine, CERC DSM 2024 + three amendments), go-live cutover checklist
- **renewables.html** – Wind and solar asset monitoring dashboard, KPI definitions and alert rules
- **resume.html** – resume viewer (PDF on desktop, page images on phones) with download; files in `resume/`
- **index.html** – FreshBasket case study: discovery, As-Is/To-Be swimlanes, user stories, RICE prioritisation, UAT tracker
- **ecommerce.html** – E-commerce web portal: annotated wireframe, SOW, requirements register, change control
- **grocery.html** – Grocery delivery app: sprint burndowns, scrum cadence, feedback themes, gap analysis, API tests
- **qa.html** – Web app QA: defect lifecycle, test plan, test cases, bug report, traceability matrix

All product names and figures are representative samples recreated for this portfolio; no client data is included.

`tools/validate_schedule.py` compares two 96-block net schedule files and writes an HTML report (Python standard library only; run `make_sample_data.py` first for sample inputs).

After editing `shared.css`, `ui.js` or `dsm-engine.js`, run `python tools/bump_assets.py` so every page links the new version and browsers never mix fresh pages with a cached stylesheet.

Plain HTML/CSS/JS with no build step, so any static host serves it as-is.

## Free hosting options

| Host | How | Free URL |
|---|---|---|
| GitHub Pages | Settings → Pages → Deploy from branch `main`, folder `/` | `ektasharma-github.github.io/aayush-ba-portfolio` |
| Cloudflare (live) | Workers & Pages, connected to this repo; deploy command `npx wrangler deploy` reads `wrangler.jsonc`, and `.assetsignore` keeps repo-only files off the site | [aayush-ba-portfolio.aayush-bhasker.workers.dev](https://aayush-ba-portfolio.aayush-bhasker.workers.dev/) |
| Netlify | Add new site → Import from Git → this repo (reads `netlify.toml`), or drag the zip onto app.netlify.com/drop | `<name>.netlify.app` |
| Vercel | Add New → Project → import this repo, framework *Other*, no build command (reads `vercel.json`) | `<name>.vercel.app` |
| Render | New → Blueprint → this repo (reads `render.yaml`) | `<name>.onrender.com` |

Git-connected hosts redeploy automatically on every push to `main`. `_headers` sets security and cache headers on Netlify and Cloudflare Pages; `vercel.json` does the same on Vercel.
