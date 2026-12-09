# ShinraBanshouNoRyuushin — Automated GitHub Pages SEO Hub

Live site: **[https://shinrabanshounoryuushin.github.io](https://shinrabanshounoryuushin.github.io)**

This repository automatically builds and deploys the search-engine-indexed portfolio, per-repository landing pages, structured JSON-LD (`Person` + `SoftwareApplication`), `sitemap.xml`, `robots.txt`, and `llms.txt` for **[ShinraBanshouNoRyuushin](https://github.com/ShinraBanshouNoRyuushin)**, and broadcasts every update to **IndexNow** (Bing, DuckDuckGo, Yandex, Naver, Seznam, Copilot, and ChatGPT Search).

## How Automation Works

1. **Daily + On-Demand Sync (`.github/workflows/seo_pages_and_indexnow.yml`)**: Queries the live GitHub REST API for all public repositories owned by `ShinraBanshouNoRyuushin` along with their latest releases, descriptions, topics, and timestamps.
2. **Static SEO Site Generation (`scripts/build_site.py`)**: Generates `_site/index.html`, individual `/projects/<repo>/index.html` landing pages, `sitemap.xml`, `robots.txt`, `llms.txt`, and the `<INDEXNOW_KEY>.txt` verification file.
3. **GitHub Pages Deployment**: Deploys `_site/` directly via `actions/deploy-pages@v5`.
4. **Automated IndexNow Ping (`scripts/submit_indexnow.py`)**: Extracts every URL from `sitemap.xml` and submits it to `https://api.indexnow.org/IndexNow` after deployment.

## Optional Verification Variables

To verify ownership in Google Search Console or Bing Webmaster Tools without editing HTML, set repository variables under **Settings → Secrets and variables → Actions → Variables**:
- `GOOGLE_SITE_VERIFICATION`: The `content="..."` token from Google Search Console's HTML tag method.
- `BING_SITE_VERIFICATION`: The `content="..."` token from Bing Webmaster Tools (if not using 1-click Google Search Console import).
