#!/usr/bin/env python3
"""Submits all URLs from sitemap.xml to the official IndexNow API."""

import json
import os
import pathlib
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

HOST = "shinrabanshounoryuushin.github.io"
SITE_URL = f"https://{HOST}"
SITEMAP_PATH = pathlib.Path("_site/sitemap.xml")
UA = "Mozilla/5.0 (compatible; ShinraBanshouNoRyuushin-IndexNow/1.0)"


def main():
    key = os.environ.get("INDEXNOW_KEY", "").strip()
    if not key:
        print("INDEXNOW_KEY secret is not set; skipping IndexNow submission.")
        return

    # Parse URLs from live sitemap or local _site/sitemap.xml
    urls = []
    if SITEMAP_PATH.exists():
        root = ET.fromstring(SITEMAP_PATH.read_text(encoding="utf-8"))
    else:
        req = urllib.request.Request(f"{SITE_URL}/sitemap.xml", headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=20) as resp:
            root = ET.fromstring(resp.read().decode("utf-8"))

    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    for loc in root.findall("sm:url/sm:loc", ns):
        if loc.text:
            urls.append(loc.text.strip())

    if not urls:
        print("No URLs found in sitemap.xml")
        sys.exit(1)

    # Verify key file is live before submitting
    key_url = f"{SITE_URL}/{key}.txt"
    req_k = urllib.request.Request(key_url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req_k, timeout=20) as resp:
        assert resp.status == 200, f"Key file HTTP {resp.status}"
        assert resp.read().decode("utf-8").strip() == key, "Key file mismatch"

    payload = {
        "host": HOST,
        "key": key,
        "keyLocation": key_url,
        "urlList": urls,
    }
    req = urllib.request.Request(
        "https://api.indexnow.org/IndexNow",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": UA,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            status = resp.status
            body = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        status = exc.code
        body = exc.read().decode("utf-8", errors="replace")
        print(f"IndexNow HTTP {status}: {body}")
        sys.exit(1)

    print(f"IndexNow submission succeeded: HTTP {status} for {len(urls)} URLs.")
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as sf:
            sf.write("## Search Engine SEO & IndexNow Sync Report\n\n")
            sf.write(f"- **Live Hub:** {SITE_URL}/\n")
            sf.write(f"- **Sitemap:** {SITE_URL}/sitemap.xml\n")
            sf.write(f"- **IndexNow Status:** `HTTP {status}` ({len(urls)} URLs broadcast to Bing, DuckDuckGo, Yandex, Naver, Seznam)\n\n")
            sf.write("| # | Indexed URL |\n|---|---|\n")
            for i, u in enumerate(urls, 1):
                sf.write(f"| {i} | {u} |\n")


if __name__ == "__main__":
    main()
