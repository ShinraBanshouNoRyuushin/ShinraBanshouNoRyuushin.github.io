<div align="center">
  <img src="docs/assets/hero-banner.webp" alt="shinrabanshounoryuushin.github.io" width="100%" />
  <br /><br />
  <a href="https://shinrabanshounoryuushin.github.io/"><img src="https://img.shields.io/badge/Live_Site-shinrabanshounoryuushin.github.io-EC4899?style=flat-square" alt="Live Site" /></a>
  <a href="https://github.com/ShinraBanshouNoRyuushin/ShinraBanshouNoRyuushin.github.io/actions"><img src="https://img.shields.io/github/actions/workflow/status/ShinraBanshouNoRyuushin/ShinraBanshouNoRyuushin.github.io/seo_pages_and_indexnow.yml?branch=Master&style=flat-square" alt="Deploy" /></a>
</div>

Interactive portfolio, live demo showcase, and automated SEO/IndexNow hub for **ShinraBanshouNoRyuushin**.

- **Zero-dependency Python generator (`scripts/build_site.py`):** Pulls live GitHub repository and release metadata, builds the animated constellation homepage + per-project landing pages (`/projects/<repo>/`), wires multi-size favicons (`favicon.svg`, `favicon.ico`, `favicon-32x32.png`, `apple-touch-icon.png`), and outputs `sitemap.xml`, `robots.txt`, and `llms.txt`.
- **Auto-deployed via GitHub Actions:** Builds, publishes to GitHub Pages, and broadcasts updated URLs to IndexNow automatically on every push and daily at `03:00 UTC`.
