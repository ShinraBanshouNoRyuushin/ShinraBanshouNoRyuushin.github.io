#!/usr/bin/env python3
"""Zero-dependency static SEO hub & sitemap generator for ShinraBanshouNoRyuushin."""

import datetime
import html
import json
import os
import pathlib
import urllib.error
import urllib.request

OWNER = "ShinraBanshouNoRyuushin"
SITE_URL = "https://shinrabanshounoryuushin.github.io"
OUT_DIR = pathlib.Path("_site")
UA = "Mozilla/5.0 (compatible; ShinraBanshouNoRyuushin-SEO-Builder/1.0)"
EXCLUDE_FROM_PROJECTS = {f"{OWNER}.github.io", OWNER}


def gh_get(path: str):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": UA,
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(f"https://api.github.com{path}", headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        return exc.code, {}


def esc(text) -> str:
    return html.escape(str(text or ""), quote=True)


def short_date(iso_str: str) -> str:
    if not iso_str:
        return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    return iso_str[:10]


CSS = """
:root {
  --bg: #070b14;
  --surface: #0f172a;
  --surface-2: #162036;
  --border: rgba(148, 163, 184, 0.18);
  --text: #f1f5f9;
  --muted: #94a3b8;
  --accent: #38bdf8;
  --accent-2: #818cf8;
  --emerald: #34d399;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
  background: radial-gradient(circle at top right, rgba(56, 189, 248, 0.14), transparent 38%),
              radial-gradient(circle at top left, rgba(129, 140, 248, 0.14), transparent 42%),
              var(--bg);
  color: var(--text);
  line-height: 1.6;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.wrap { max-width: 1120px; margin: 0 auto; padding: 2rem 1.25rem 4rem; }
.hero {
  background: linear-gradient(135deg, rgba(15, 23, 42, 0.92), rgba(22, 32, 54, 0.85));
  border: 1px solid var(--border);
  border-radius: 20px;
  padding: 2.25rem 2rem;
  margin-bottom: 2rem;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.35);
}
.eyebrow {
  display: inline-block;
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--accent);
  background: rgba(56, 189, 248, 0.12);
  border: 1px solid rgba(56, 189, 248, 0.3);
  padding: 0.25rem 0.7rem;
  border-radius: 999px;
  margin-bottom: 0.9rem;
}
h1 { margin: 0 0 0.6rem; font-size: clamp(1.8rem, 3.6vw, 2.7rem); line-height: 1.2; }
.subtitle { margin: 0 0 1.25rem; color: var(--muted); max-width: 78ch; font-size: 1.03rem; }
.cta-row { display: flex; flex-wrap: wrap; gap: 0.75rem; margin-top: 1.1rem; }
.btn {
  display: inline-flex; align-items: center; gap: 0.45rem;
  padding: 0.58rem 1.05rem; border-radius: 10px; font-weight: 600; font-size: 0.92rem;
  border: 1px solid var(--border); background: var(--surface-2); color: var(--text);
}
.btn-primary {
  background: linear-gradient(135deg, #0284c7, #4f46e5);
  border-color: transparent; color: #fff;
}
.btn:hover { text-decoration: none; filter: brightness(1.08); }
.stats { display: flex; flex-wrap: wrap; gap: 1.25rem; margin-top: 1.25rem; color: var(--muted); font-size: 0.92rem; }
.stats strong { color: var(--text); }
.search-bar {
  width: 100%; padding: 0.75rem 1rem; border-radius: 12px;
  border: 1px solid var(--border); background: var(--surface); color: var(--text);
  font-size: 0.98rem; margin-bottom: 1.5rem;
}
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 1.25rem; }
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 1.35rem;
  display: flex; flex-direction: column; justify-content: space-between;
  transition: transform 0.15s ease, border-color 0.15s ease;
}
.card:hover { transform: translateY(-2px); border-color: rgba(56, 189, 248, 0.45); }
.card h2 { margin: 0 0 0.45rem; font-size: 1.16rem; line-height: 1.3; word-break: break-word; }
.card p { margin: 0 0 0.9rem; color: var(--muted); font-size: 0.93rem; }
.meta { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.85rem; font-size: 0.8rem; }
.pill {
  padding: 0.2rem 0.55rem; border-radius: 999px;
  background: rgba(148, 163, 184, 0.12); color: var(--text); border: 1px solid var(--border);
}
.pill-rel { background: rgba(52, 211, 153, 0.14); color: var(--emerald); border-color: rgba(52, 211, 153, 0.32); }
.topics { display: flex; flex-wrap: wrap; gap: 0.35rem; margin-bottom: 1rem; }
.topic { font-size: 0.75rem; padding: 0.14rem 0.5rem; border-radius: 6px; background: rgba(56, 189, 248, 0.1); color: #7dd3fc; }
.card-links { display: flex; flex-wrap: wrap; gap: 0.75rem; font-size: 0.88rem; font-weight: 600; padding-top: 0.65rem; border-top: 1px solid var(--border); }
.breadcrumb { font-size: 0.88rem; color: var(--muted); margin-bottom: 1rem; }
.detail-box {
  background: var(--surface); border: 1px solid var(--border); border-radius: 16px;
  padding: 1.5rem; margin-top: 1.25rem;
}
.detail-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; margin-top: 1rem; }
.kv { background: var(--surface-2); border: 1px solid var(--border); border-radius: 12px; padding: 0.9rem 1rem; }
.kv .k { font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.08em; color: var(--muted); }
.kv .v { font-size: 1rem; font-weight: 600; margin-top: 0.2rem; }
footer {
  margin-top: 3rem; padding-top: 1.5rem; border-top: 1px solid var(--border);
  color: var(--muted); font-size: 0.86rem; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0.75rem;
}
"""


def verification_meta_tags() -> str:
    tags = []
    gsv = os.environ.get("GOOGLE_SITE_VERIFICATION", "").strip()
    if gsv:
        tags.append(f'  <meta name="google-site-verification" content="{esc(gsv)}">')
    bsv = os.environ.get("BING_SITE_VERIFICATION", "").strip()
    if bsv:
        tags.append(f'  <meta name="msvalidate.01" content="{esc(bsv)}">')
    return "\n".join(tags)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    now_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    st_u, user = gh_get(f"/users/{OWNER}")
    if st_u != 200:
        raise RuntimeError(f"Failed to fetch user profile: HTTP {st_u}")

    st_r, repos = gh_get(f"/users/{OWNER}/repos?per_page=100&type=public&sort=updated")
    if st_r != 200:
        raise RuntimeError(f"Failed to fetch public repos: HTTP {st_r}")

    projects = []
    for r in repos:
        if r.get("fork") or r.get("private"):
            continue
        if r["name"] in EXCLUDE_FROM_PROJECTS:
            continue
        st_rel, rel = gh_get(f"/repos/{OWNER}/{r['name']}/releases/latest")
        latest_tag = rel.get("tag_name") if st_rel == 200 else None
        latest_url = rel.get("html_url") if st_rel == 200 else f"{r['html_url']}/releases"
        latest_date = rel.get("published_at") if st_rel == 200 else r.get("pushed_at")
        projects.append(
            {
                "name": r["name"],
                "description": r.get("description") or f"{r['name']} — open-source project by {OWNER}.",
                "html_url": r["html_url"],
                "language": r.get("language") or "Multi-Language",
                "default_branch": r.get("default_branch") or "Master",
                "topics": r.get("topics") or [],
                "stars": r.get("stargazers_count", 0),
                "forks": r.get("forks_count", 0),
                "license": (r.get("license") or {}).get("spdx_id") or "Open Source",
                "pushed_at": r.get("pushed_at") or now_iso,
                "latest_tag": latest_tag,
                "latest_url": latest_url,
                "latest_date": latest_date or r.get("pushed_at") or now_iso,
                "page_url": f"{SITE_URL}/projects/{r['name']}/",
            }
        )

    projects.sort(key=lambda x: x["name"].lower())

    display_name = user.get("name") or OWNER
    bio = user.get("bio") or f"Open-source C++23 Windows systems engineering and utilities by {OWNER}."
    ver_tags = verification_meta_tags()

    # Build JSON-LD for homepage
    item_list = []
    for idx, p in enumerate(projects, start=1):
        sw = {
            "@type": "SoftwareApplication",
            "name": p["name"],
            "description": p["description"],
            "url": p["page_url"],
            "codeRepository": p["html_url"],
            "operatingSystem": "Windows 10, Windows 11",
            "applicationCategory": "UtilitiesApplication",
            "author": {"@type": "Person", "name": display_name, "alternateName": OWNER, "url": f"https://github.com/{OWNER}"},
        }
        if p["latest_tag"]:
            sw["softwareVersion"] = p["latest_tag"]
            sw["downloadUrl"] = p["latest_url"]
        item_list.append({"@type": "ListItem", "position": idx, "item": sw})

    home_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person",
                "name": display_name,
                "alternateName": OWNER,
                "url": SITE_URL,
                "description": bio,
                "sameAs": [f"https://github.com/{OWNER}"],
            },
            {
                "@type": "WebSite",
                "name": f"{OWNER} — Open-Source Software & GitHub Portfolio",
                "url": SITE_URL,
            },
            {
                "@type": "ItemList",
                "name": f"{OWNER} Public GitHub Repositories",
                "numberOfItems": len(projects),
                "itemListElement": item_list,
            },
        ],
    }

    cards_html = []
    for p in projects:
        topics_html = "".join(f'<span class="topic">{esc(t)}</span>' for t in p["topics"][:8])
        rel_pill = f'<span class="pill pill-rel">{esc(p["latest_tag"])}</span>' if p["latest_tag"] else '<span class="pill">Active Dev</span>'
        search_blob = esc(" ".join([p["name"], p["description"], p["language"], " ".join(p["topics"])]).lower())
        cards_html.append(
            f"""      <article class="card" data-search="{search_blob}">
        <div>
          <div class="meta">
            <span class="pill">{esc(p['language'])}</span>
            {rel_pill}
            <span class="pill">{esc(p['license'])}</span>
          </div>
          <h2><a href="projects/{esc(p['name'])}/">{esc(p['name'])}</a></h2>
          <p>{esc(p['description'])}</p>
          <div class="topics">{topics_html}</div>
        </div>
        <div class="card-links">
          <a href="projects/{esc(p['name'])}/">Project Page →</a>
          <a href="{esc(p['html_url'])}" rel="noopener">GitHub</a>
          <a href="{esc(p['latest_url'])}" rel="noopener">Releases</a>
        </div>
      </article>"""
        )

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(OWNER)} ({esc(display_name)}) — Open-Source C++23 &amp; Windows Software</title>
  <meta name="description" content="{esc(bio)} Explore {len(projects)} open-source GitHub repositories, native Windows C++23 utilities, releases, and documentation.">
  <link rel="canonical" href="{SITE_URL}/">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{esc(OWNER)} — Open-Source Software &amp; GitHub Repositories">
  <meta property="og:description" content="{esc(bio)}">
  <meta property="og:url" content="{SITE_URL}/">
  <meta name="twitter:card" content="summary_large_image">
{ver_tags}
  <script type="application/ld+json">{json.dumps(home_ld, ensure_ascii=False)}</script>
  <style>{CSS}</style>
</head>
<body>
  <main class="wrap">
    <section class="hero">
      <span class="eyebrow">Official GitHub Portfolio &amp; Software Index</span>
      <h1>{esc(OWNER)}</h1>
      <p class="subtitle">{esc(bio)}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="https://github.com/{esc(OWNER)}" rel="noopener">GitHub Profile →</a>
        <a class="btn" href="https://github.com/{esc(OWNER)}?tab=repositories" rel="noopener">All Repositories</a>
        <a class="btn" href="{SITE_URL}/sitemap.xml">Sitemap</a>
        <a class="btn" href="{SITE_URL}/llms.txt">llms.txt</a>
      </div>
      <div class="stats">
        <span><strong>{len(projects)}</strong> Public Software Repositories</span>
        <span><strong>C++23 / Windows</strong> Systems &amp; Networking Focus</span>
        <span>Last Synced: <strong>{short_date(now_iso)}</strong></span>
      </div>
    </section>

    <input id="q" class="search-bar" type="search" placeholder="Filter repositories by name, topic, or technology (e.g. C++, Wintun, Telegram, OCR, NTFS)..." aria-label="Filter repositories">

    <section class="grid" id="grid">
{chr(10).join(cards_html)}
    </section>

    <footer>
      <span>&copy; {datetime.datetime.now(datetime.timezone.utc).year} {esc(OWNER)} ({esc(display_name)})</span>
      <span>Auto-synced via GitHub Actions &amp; IndexNow • <a href="https://github.com/{esc(OWNER)}/{esc(OWNER)}.github.io">Source</a></span>
    </footer>
  </main>
  <script>
    const q = document.getElementById('q');
    const cards = Array.from(document.querySelectorAll('.card'));
    q.addEventListener('input', () => {{
      const v = q.value.trim().toLowerCase();
      cards.forEach(c => c.style.display = (!v || c.dataset.search.includes(v)) ? '' : 'none');
    }});
  </script>
</body>
</html>
"""
    (OUT_DIR / "index.html").write_text(index_html, encoding="utf-8")

    # Build dedicated per-repo SEO landing pages
    sitemap_entries = [
        (f"{SITE_URL}/", short_date(now_iso), "daily", "1.0"),
    ]

    for p in projects:
        proj_dir = OUT_DIR / "projects" / p["name"]
        proj_dir.mkdir(parents=True, exist_ok=True)
        repo_ld = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "SoftwareApplication",
                    "name": p["name"],
                    "description": p["description"],
                    "url": p["page_url"],
                    "codeRepository": p["html_url"],
                    "programmingLanguage": p["language"],
                    "operatingSystem": "Windows 10, Windows 11",
                    "applicationCategory": "UtilitiesApplication",
                    "keywords": ", ".join(p["topics"]),
                    "dateModified": short_date(p["pushed_at"]),
                    "author": {"@type": "Person", "name": display_name, "alternateName": OWNER, "url": f"https://github.com/{OWNER}"},
                    **({"softwareVersion": p["latest_tag"], "downloadUrl": p["latest_url"]} if p["latest_tag"] else {}),
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": OWNER, "item": f"{SITE_URL}/"},
                        {"@type": "ListItem", "position": 2, "name": p["name"], "item": p["page_url"]},
                    ],
                },
            ],
        }
        topics_html = "".join(f'<span class="topic">{esc(t)}</span>' for t in p["topics"])
        proj_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(p['name'])} — {esc(OWNER)}</title>
  <meta name="description" content="{esc(p['description'])}">
  <link rel="canonical" href="{esc(p['page_url'])}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{esc(p['name'])} — Open-Source Software by {esc(OWNER)}">
  <meta property="og:description" content="{esc(p['description'])}">
  <meta property="og:url" content="{esc(p['page_url'])}">
  <script type="application/ld+json">{json.dumps(repo_ld, ensure_ascii=False)}</script>
  <style>{CSS}</style>
</head>
<body>
  <main class="wrap">
    <nav class="breadcrumb"><a href="{SITE_URL}/">← {esc(OWNER)} Portfolio</a> / {esc(p['name'])}</nav>
    <section class="hero">
      <span class="eyebrow">{esc(p['language'])} • {esc(p['license'])}</span>
      <h1>{esc(p['name'])}</h1>
      <p class="subtitle">{esc(p['description'])}</p>
      <div class="topics">{topics_html}</div>
      <div class="cta-row">
        <a class="btn btn-primary" href="{esc(p['html_url'])}" rel="noopener">View Source on GitHub →</a>
        <a class="btn" href="{esc(p['latest_url'])}" rel="noopener">Latest Release {esc(p['latest_tag'] or '')}</a>
        <a class="btn" href="{esc(p['html_url'])}/tree/old-versions" rel="noopener">Version History &amp; Diffs</a>
        <a class="btn" href="{esc(p['html_url'])}/issues" rel="noopener">Issues</a>
      </div>
    </section>

    <section class="detail-box">
      <h2 style="margin-top:0">Repository Telemetry &amp; Metadata</h2>
      <div class="detail-grid">
        <div class="kv"><div class="k">Latest Release</div><div class="v">{esc(p['latest_tag'] or 'In Active Development')}</div></div>
        <div class="kv"><div class="k">Primary Language</div><div class="v">{esc(p['language'])}</div></div>
        <div class="kv"><div class="k">Default Branch</div><div class="v">{esc(p['default_branch'])}</div></div>
        <div class="kv"><div class="k">Last Updated</div><div class="v">{short_date(p['pushed_at'])}</div></div>
      </div>
    </section>

    <footer>
      <span>Maintained by <a href="https://github.com/{esc(OWNER)}">{esc(OWNER)}</a></span>
      <span><a href="{SITE_URL}/">Back to All Projects</a></span>
    </footer>
  </main>
</body>
</html>
"""
        (proj_dir / "index.html").write_text(proj_html, encoding="utf-8")
        sitemap_entries.append((p["page_url"], short_date(p["pushed_at"]), "weekly", "0.9"))

    # Write sitemap.xml
    url_blocks = []
    for loc, lastmod, freq, prio in sitemap_entries:
        url_blocks.append(
            f"  <url>\n    <loc>{esc(loc)}</loc>\n    <lastmod>{lastmod}</lastmod>\n    <changefreq>{freq}</changefreq>\n    <priority>{prio}</priority>\n  </url>"
        )
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(url_blocks)
        + "\n</urlset>\n"
    )
    (OUT_DIR / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    # Write robots.txt
    robots_txt = f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n"
    (OUT_DIR / "robots.txt").write_text(robots_txt, encoding="utf-8")

    # Write llms.txt for AI search crawlers
    llms_lines = [
        f"# {OWNER} ({display_name})",
        "",
        f"> {bio}",
        "",
        f"- GitHub Profile: https://github.com/{OWNER}",
        f"- Official Portfolio Hub: {SITE_URL}/",
        f"- XML Sitemap: {SITE_URL}/sitemap.xml",
        "",
        "## Public Open-Source Repositories",
        "",
    ]
    for p in projects:
        ver = f" (Latest: {p['latest_tag']})" if p["latest_tag"] else ""
        llms_lines.append(f"- [{p['name']}]({p['page_url']}){ver}: {p['description']} — GitHub: {p['html_url']}")
    (OUT_DIR / "llms.txt").write_text("\n".join(llms_lines) + "\n", encoding="utf-8")

    # Write IndexNow key verification file if secret is provided
    indexnow_key = os.environ.get("INDEXNOW_KEY", "").strip()
    if indexnow_key:
        (OUT_DIR / f"{indexnow_key}.txt").write_text(indexnow_key, encoding="utf-8")

    print(f"Built {len(sitemap_entries)} pages (index + {len(projects)} repo landing pages), sitemap.xml, robots.txt, llms.txt.")


if __name__ == "__main__":
    main()
