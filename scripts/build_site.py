#!/usr/bin/env python3
"""Zero-dependency interactive portfolio, live demo showcase & SEO generator for ShinraBanshouNoRyuushin."""

import datetime
import html
import json
import os
import pathlib
import shutil
import urllib.error
import urllib.request

OWNER = "ShinraBanshouNoRyuushin"
SITE_URL = "https://shinrabanshounoryuushin.github.io"
OUT_DIR = pathlib.Path("_site")
ASSETS_SRC = pathlib.Path("assets")
UA = "Mozilla/5.0 (compatible; ShinraBanshouNoRyuushin-SEO-Builder/2.0)"
EXCLUDE_FROM_PROJECTS = {f"{OWNER}.github.io", OWNER}

# Curated showcase metadata (media, accents, categories, verified metrics) synced to live repos
PROJECT_META = {
    "Versatile-Internet-Router-with-User-system-Stability-VIRUS": {
        "short": "VIRUS Router",
        "category": "networking",
        "accent": "#F59E0B",
        "badge": "0 Kernel Drivers",
        "metric": "963/963 tests · .ppx parity",
        "demo": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Versatile-Internet-Router-with-User-system-Stability-VIRUS/Master/docs/assets/demo.gif",
        "og": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Versatile-Internet-Router-with-User-system-Stability-VIRUS/Master/docs/assets/social-preview.png",
        "shots": [
            ("Active Routing", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Versatile-Internet-Router-with-User-system-Stability-VIRUS/Master/docs/assets/screenshots/01_main_active_routing.png"),
            ("GreenDPI Settings", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Versatile-Internet-Router-with-User-system-Stability-VIRUS/Master/docs/assets/screenshots/02_adapter_greendpi_settings.png"),
            ("Sing-box TUN", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Versatile-Internet-Router-with-User-system-Stability-VIRUS/Master/docs/assets/screenshots/03_singbox_config_tun.png"),
            ("Privilege Tri-Slider", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Versatile-Internet-Router-with-User-system-Stability-VIRUS/Master/docs/assets/screenshots/04_privilege_trislider_system.png"),
        ],
        "specs": [("Core", "User-space sing-box + gVisor TUN"), ("Kernel Drivers", "0 (Zero Fecf pool leak risk)"), ("Profiles", "Proxifier v4 .ppx XML parity"), ("Parameters", "All 107 sing-box options + GreenDPI")],
    },
    "System-Memory-Manager": {
        "short": "System Memory Manager",
        "category": "systems",
        "accent": "#3B82F6",
        "badge": "46.7 ms Clean",
        "metric": "16-thread NTAPI · 0% exclusion eviction",
        "demo": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/System-Memory-Manager/Master/docs/assets/demo.gif",
        "og": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/System-Memory-Manager/Master/docs/assets/social-preview.png",
        "shots": [
            ("Overview & Clean", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/System-Memory-Manager/Master/docs/assets/screenshots/01_overview_clean.png"),
            ("Process Inspector", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/System-Memory-Manager/Master/docs/assets/screenshots/02_processes_inspector.png"),
            ("Memory Telemetry", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/System-Memory-Manager/Master/docs/assets/screenshots/03_memory_telemetry.png"),
            ("Kernel Leak Hunter", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/System-Memory-Manager/Master/docs/assets/screenshots/04_kernel_leak_hunter.png"),
        ],
        "specs": [("Trim Speed", "46.7–62 ms parallel (16 workers)"), ("Startup", "924 ms cold Win32 launch"), ("Exclusions", "QUOTA_LIMITS_HARDWS_MIN_ENABLE (0% eviction)"), ("Diagnostics", "Kernel Pool Tag + ETW Leak Attribution")],
    },
    "Volume-Optimization-and-Inline-Densifier-VOID": {
        "short": "VOID Densifier",
        "category": "systems",
        "accent": "#8B5CF6",
        "badge": "NTFS WOF LZX",
        "metric": "Direct WOF API · Lossless savings",
        "demo": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Volume-Optimization-and-Inline-Densifier-VOID/Master/docs/assets/demo.gif",
        "og": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Volume-Optimization-and-Inline-Densifier-VOID/Master/docs/assets/social-preview.png",
        "shots": [
            ("Launch & Target", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Volume-Optimization-and-Inline-Densifier-VOID/Master/docs/assets/screenshots/01_void_launch_idle.png"),
            ("Active Compression", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Volume-Optimization-and-Inline-Densifier-VOID/Master/docs/assets/screenshots/02_void_compress_active.png"),
            ("Analyze Savings", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Volume-Optimization-and-Inline-Densifier-VOID/Master/docs/assets/screenshots/03_void_analyze_complete.png"),
            ("Decompress Verify", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Volume-Optimization-and-Inline-Densifier-VOID/Master/docs/assets/screenshots/04_void_decompress_verify.png"),
        ],
        "specs": [("Algorithms", "XPRESS4K / XPRESS8K / XPRESS16K / LZX"), ("Accounting", "Exact GetCompressedFileSizeW delta"), ("Privileges", "User | SYSTEM | TrustedInstaller tri-slider"), ("Safety", "100% read-transparent & lossless undo")],
    },
    "TeleStreamBot": {
        "short": "TeleStreamBot",
        "category": "media",
        "accent": "#29B6F6",
        "badge": "200 Mbps Batch-8",
        "metric": "32 MiB Fair-Share TDLib · Split SOCKS5",
        "demo": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/TeleStreamBot/Master/docs/assets/demo_upload_queue.gif",
        "og": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/TeleStreamBot/Master/docs/assets/social-preview.png",
        "shots": [
            ("Chat Workspace", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/TeleStreamBot/Master/docs/assets/live_chat_workspace.png"),
            ("10×500 MB Queue", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/TeleStreamBot/Master/docs/assets/live_upload_queue_10x500mb.png"),
            ("Comments View", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/TeleStreamBot/Master/docs/assets/live_comments_view.png"),
            ("Engineering Settings", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/TeleStreamBot/Master/docs/assets/live_settings_view.png"),
        ],
        "specs": [("TDLib Patch", "32 MiB budget + Mode::FairShare"), ("Concurrency", "8 simultaneous files (10×500 MB verified)"), ("Proxy Split", "Upload / Download / General SOCKS5"), ("UI Stack", "Native C++23 + WebView2 Control Room")],
    },
    "Windows-Instant-Replay": {
        "short": "Windows Instant Replay",
        "category": "media",
        "accent": "#FF2E63",
        "badge": "2.1 MB Idle",
        "metric": "WASAPI loopback · RAM ClockRing",
        "demo": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Windows-Instant-Replay/Master/docs/assets/demo_hud_navigation.gif",
        "og": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Windows-Instant-Replay/Master/docs/assets/social-preview.png",
        "shots": [
            ("Dashboard Player", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Windows-Instant-Replay/Master/docs/assets/live_dashboard_player.png"),
            ("Media Metrics", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Windows-Instant-Replay/Master/docs/assets/live_media_metrics.png"),
            ("System Settings", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Windows-Instant-Replay/Master/docs/assets/live_system_settings.png"),
            ("Toast & Logs", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Windows-Instant-Replay/Master/docs/assets/live_logs_and_popups.png"),
        ],
        "specs": [("Memory", "8.9 MB active / 2.1 MB after EmptyWorkingSet"), ("Audio", "Direct COM WASAPI Loopback"), ("HUD Overlay", "Focus-safe WS_EX_NOACTIVATE toast"), ("Controls", "140 settings · 16 HUD groups · FFmpeg player")],
    },
    "Yomitan-Desktop": {
        "short": "YomiTanDesktop",
        "category": "media",
        "accent": "#A855F7",
        "badge": "0 MB VRAM OCR",
        "metric": "6-model CPU ONNX · Yomitan 26.11",
        "demo": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Yomitan-Desktop/master/docs/assets/demo.gif",
        "og": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Yomitan-Desktop/master/docs/assets/social-preview.png",
        "shots": [
            ("Settings & Preview", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Yomitan-Desktop/master/tests/lbbdsa_p1/p1_01_settings_top.png"),
            ("Recommended Dicts", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Yomitan-Desktop/master/tests/lbbdsa_p1/p1_02_recommended_modal.png"),
            ("Backup & Sync", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Yomitan-Desktop/master/tests/lbbdsa_p1/p1_03_settings_backup.png"),
            ("JSON Import", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Yomitan-Desktop/master/tests/lbbdsa_p1/p1_04_after_json_import.png"),
        ],
        "specs": [("Dictionary", "Embedded official Yomitan 26.11.10.0"), ("OCR Models", "PP-OCRv6, NDLOCR-Lite, MeikiOCR, Manga-OCR, WinRT"), ("Upscaler", "Real-ESRGAN General x4v3 on CPU (0 MB VRAM)"), ("Contours", "Adaptive Otsu + MAD 1 px glyph outlines")],
    },
    "GreenDPI-Circumvention": {
        "short": "GreenDPI",
        "category": "networking",
        "accent": "#10B981",
        "badge": "Wintun Bypass",
        "metric": "TLS 1.3 SNI split · Zero System Proxy",
        "demo": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/GreenDPI-Circumvention/Master/docs/assets/demo.gif",
        "og": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/GreenDPI-Circumvention/Master/docs/assets/social-preview.png",
        "shots": [
            ("GreenTunnel Engine", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/GreenDPI-Circumvention/Master/docs/assets/screenshots/01_greentunnel_engine.png"),
            ("Wintun Profile", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/GreenDPI-Circumvention/Master/docs/assets/screenshots/02_wintun_adapter.png"),
            ("Service Deps", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/GreenDPI-Circumvention/Master/docs/assets/screenshots/03_service_deps.png"),
            ("Live Console", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/GreenDPI-Circumvention/Master/docs/assets/screenshots/04_live_console.png"),
        ],
        "specs": [("Adapter", "Persistent wintun.dll (10.77.0.1:10808)"), ("TLS Evasion", "3-segment Post-Quantum TLS 1.3 SNI split"), ("DNS", "Built-in TCP/53 DoH interceptor"), ("System Proxy", "Untouched — works for games & CLI tools")],
    },
    "Application-Development-Laboratory-Repository": {
        "short": "Dev Lab",
        "category": "lab",
        "accent": "#06B6D4",
        "badge": "Per-Branch Lab",
        "metric": "qBittorrent Nyaa.si + AniList · MP4 Video",
        "demo": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Application-Development-Laboratory-Repository/qbittorrent-nyaasi-anilist/docs/assets/demo.gif",
        "video": "https://github.com/ShinraBanshouNoRyuushin/Application-Development-Laboratory-Repository/releases/download/v4.1-lbbdsa-verified/qbt_lbbdsa_gui_recording.mp4",
        "og": "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Application-Development-Laboratory-Repository/Master/docs/assets/social-preview.png",
        "shots": [
            ("qBittorrent Search", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Application-Development-Laboratory-Repository/qbittorrent-nyaasi-anilist/docs/assets/screenshots/01_qbt_search_results.png"),
            ("Control Center", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Application-Development-Laboratory-Repository/qbittorrent-nyaasi-anilist/docs/assets/screenshots/02_control_center_overview.png"),
            ("AniList Settings", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Application-Development-Laboratory-Repository/qbittorrent-nyaasi-anilist/docs/assets/screenshots/03_anilist_settings.png"),
            ("Matcher Doctor", "https://raw.githubusercontent.com/ShinraBanshouNoRyuushin/Application-Development-Laboratory-Repository/qbittorrent-nyaasi-anilist/docs/assets/screenshots/04_matcher_doctor.png"),
        ],
        "specs": [("Branches", "qbittorrent-nyaasi-anilist · python-instant-replay"), ("GUI Host", "NyaasiControlCenter.exe (294 KB C++20 WebView2)"), ("Archive Layout", "old-versions/<branch-name>/<version>/"), ("Video Demo", "Full Windows VM MP4 recording available")],
    },
}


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


def favicon_links() -> str:
    return """  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="icon" href="/favicon-32x32.png" sizes="32x32" type="image/png" />
  <link rel="shortcut icon" href="/favicon.ico" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180" />
  <meta name="theme-color" content="#070b14" />"""


CSS = """
:root {
  --bg: #050811;
  --bg-2: #0a1020;
  --surface: rgba(15, 23, 42, 0.72);
  --surface-solid: #0f172a;
  --border: rgba(148, 163, 184, 0.16);
  --border-bright: rgba(148, 163, 184, 0.34);
  --text: #f8fafc;
  --muted: #94a3b8;
  --accent: #38bdf8;
  --accent-2: #818cf8;
  --pink: #ec4899;
  --emerald: #10b981;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.6;
  overflow-x: hidden;
  min-height: 100vh;
}
#bg-canvas {
  position: fixed;
  inset: 0;
  z-index: 0;
  pointer-events: none;
}
.aurora {
  position: fixed;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  background:
    radial-gradient(600px circle at 15% 12%, rgba(56, 189, 248, 0.14), transparent 60%),
    radial-gradient(560px circle at 85% 18%, rgba(236, 72, 153, 0.12), transparent 58%),
    radial-gradient(640px circle at 50% 88%, rgba(129, 140, 248, 0.11), transparent 60%);
  animation: auroraShift 16s ease-in-out infinite alternate;
}
@keyframes auroraShift {
  0% { filter: hue-rotate(0deg) saturate(1); }
  100% { filter: hue-rotate(18deg) saturate(1.15); }
}
.shell { position: relative; z-index: 1; max-width: 1220px; margin: 0 auto; padding: 0 24px 80px; }

/* Glass Navbar */
.nav {
  position: sticky; top: 14px; z-index: 40;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
  margin: 14px auto 0; max-width: 1220px; padding: 12px 20px;
  background: rgba(7, 11, 20, 0.72);
  backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
  border: 1px solid var(--border); border-radius: 16px;
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.45);
}
.brand { display: flex; align-items: center; gap: 11px; text-decoration: none; color: var(--text); font-weight: 800; letter-spacing: -0.02em; font-size: 1rem; }
.brand img { width: 28px; height: 28px; border-radius: 7px; }
.nav-links { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.nav-links a {
  color: var(--muted); text-decoration: none; font-size: 0.88rem; font-weight: 600;
  padding: 6px 12px; border-radius: 10px; transition: all .2s ease;
}
.nav-links a:hover { color: var(--text); background: rgba(255, 255, 255, 0.06); }
.nav-cta {
  background: linear-gradient(135deg, var(--accent), var(--accent-2)) !important;
  color: #050811 !important; font-weight: 700 !important;
}
.nav-cta:hover { filter: brightness(1.12); transform: translateY(-1px); }

/* Hero */
.hero { padding: 72px 0 42px; text-align: center; }
.eyebrow {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 6px 14px; border-radius: 999px;
  background: rgba(56, 189, 248, 0.1); border: 1px solid rgba(56, 189, 248, 0.3);
  color: var(--accent); font-size: 0.8rem; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase;
}
.pulse-dot { width: 8px; height: 8px; border-radius: 50%; background: var(--emerald); box-shadow: 0 0 12px var(--emerald); animation: pulse 2s infinite; }
@keyframes pulse { 0%,100% { transform: scale(1); opacity: 1; } 50% { transform: scale(1.35); opacity: 0.55; } }

h1 {
  margin: 22px auto 16px; max-width: 900px;
  font-size: clamp(2.3rem, 5.4vw, 4.1rem); font-weight: 900; line-height: 1.07; letter-spacing: -0.035em;
  background: linear-gradient(135deg, #ffffff 10%, #bae6fd 52%, #f472b6 96%);
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}
.hero-sub { max-width: 680px; margin: 0 auto 28px; font-size: 1.12rem; color: var(--muted); }
.type-line {
  display: inline-block; font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
  font-size: 0.92rem; color: #e2e8f0; padding: 8px 16px; border-radius: 12px;
  background: rgba(15, 23, 42, 0.85); border: 1px solid var(--border);
  margin-bottom: 28px;
}
.cursor { display: inline-block; width: 8px; height: 1em; background: var(--accent); vertical-align: -2px; margin-left: 4px; animation: blink 1s step-end infinite; }
@keyframes blink { 50% { opacity: 0; } }

.hero-actions { display: flex; justify-content: center; gap: 12px; flex-wrap: wrap; }
.btn {
  display: inline-flex; align-items: center; gap: 8px; padding: 12px 22px; border-radius: 12px;
  font-weight: 700; font-size: 0.94rem; text-decoration: none; cursor: pointer; border: 1px solid transparent;
  transition: transform .18s ease, box-shadow .18s ease, background .18s ease;
}
.btn-primary { background: linear-gradient(135deg, var(--accent), var(--accent-2)); color: #050811; box-shadow: 0 8px 28px rgba(56, 189, 248, 0.28); }
.btn-primary:hover { transform: translateY(-2px); box-shadow: 0 12px 34px rgba(56, 189, 248, 0.4); }
.btn-ghost { background: rgba(15, 23, 42, 0.72); color: var(--text); border-color: var(--border); }
.btn-ghost:hover { border-color: var(--border-bright); background: rgba(30, 41, 59, 0.85); transform: translateY(-2px); }

/* Stats Strip */
.stats {
  display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px;
  margin: 44px 0 36px;
}
@media (max-width: 760px) { .stats { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
.stat {
  padding: 20px; border-radius: 16px; background: var(--surface); border: 1px solid var(--border);
  backdrop-filter: blur(12px); text-align: center;
}
.stat-val { font-size: 1.85rem; font-weight: 900; letter-spacing: -0.03em; color: var(--text); }
.stat-lbl { font-size: 0.82rem; color: var(--muted); font-weight: 600; margin-top: 2px; }

/* Filter & Search Bar */
.toolbar {
  display: flex; align-items: center; justify-content: space-between; gap: 14px; flex-wrap: wrap;
  margin-bottom: 24px;
}
.pills { display: flex; gap: 8px; flex-wrap: wrap; }
.pill {
  padding: 8px 15px; border-radius: 999px; border: 1px solid var(--border);
  background: rgba(15, 23, 42, 0.65); color: var(--muted); font-size: 0.85rem; font-weight: 700;
  cursor: pointer; transition: all .18s ease;
}
.pill:hover { color: var(--text); border-color: var(--border-bright); }
.pill.active { background: var(--text); color: #050811; border-color: var(--text); }
.search {
  flex: 1; min-width: 220px; max-width: 340px; padding: 10px 15px; border-radius: 12px;
  border: 1px solid var(--border); background: rgba(15, 23, 42, 0.85); color: var(--text);
  font-size: 0.9rem; outline: none; transition: border-color .2s ease;
}
.search:focus { border-color: var(--accent); box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.16); }

/* Project Grid & Interactive 3D Spotlight Cards */
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(350px, 1fr)); gap: 20px; }
@media (max-width: 480px) { .grid { grid-template-columns: 1fr; } }
.card {
  position: relative; display: flex; flex-direction: column;
  border-radius: 20px; overflow: hidden;
  background: var(--surface); border: 1px solid var(--border);
  backdrop-filter: blur(14px);
  transition: transform .22s ease, border-color .22s ease, box-shadow .22s ease;
  will-change: transform;
}
.card::before {
  content: ""; position: absolute; inset: 0; opacity: 0; pointer-events: none; transition: opacity .25s ease;
  background: radial-gradient(420px circle at var(--mx, 50%) var(--my, 50%), rgba(255,255,255,0.09), transparent 55%);
}
.card:hover::before { opacity: 1; }
.card:hover { border-color: var(--card-accent, var(--accent)); box-shadow: 0 20px 50px rgba(0, 0, 0, 0.55); }
.card.hidden { display: none; }

.card-media {
  position: relative; aspect-ratio: 16 / 9; background: #070b14; overflow: hidden; cursor: pointer;
  border-bottom: 1px solid var(--border);
}
.card-media img {
  width: 100%; height: 100%; object-fit: cover; display: block;
  transition: transform .4s ease;
}
.card:hover .card-media img { transform: scale(1.04); }
.media-badge {
  position: absolute; top: 12px; left: 12px;
  padding: 5px 11px; border-radius: 999px; font-size: 0.74rem; font-weight: 800;
  background: rgba(5, 8, 17, 0.84); border: 1px solid var(--card-accent, var(--accent));
  color: var(--text); backdrop-filter: blur(8px);
}
.play-chip {
  position: absolute; bottom: 12px; right: 12px;
  padding: 6px 12px; border-radius: 999px; font-size: 0.76rem; font-weight: 700;
  background: rgba(5, 8, 17, 0.85); color: #fff; border: 1px solid rgba(255,255,255,0.2);
  backdrop-filter: blur(8px);
}

.card-body { padding: 20px; display: flex; flex-direction: column; flex: 1; gap: 10px; }
.card-head { display: flex; align-items: baseline; justify-content: space-between; gap: 10px; }
.card-title { margin: 0; font-size: 1.2rem; font-weight: 800; letter-spacing: -0.02em; }
.card-title a { color: var(--text); text-decoration: none; }
.card-title a:hover { color: var(--card-accent, var(--accent)); }
.ver { font-family: ui-monospace, monospace; font-size: 0.78rem; padding: 3px 8px; border-radius: 8px; background: rgba(255,255,255,0.06); color: var(--muted); white-space: nowrap; }
.card-desc { margin: 0; font-size: 0.92rem; color: var(--muted); flex: 1; }
.card-metric {
  font-family: ui-monospace, monospace; font-size: 0.8rem; color: #cbd5e1;
  padding: 7px 11px; border-radius: 10px; background: rgba(5, 8, 17, 0.65); border: 1px solid var(--border);
}
.card-foot { display: flex; align-items: center; justify-content: space-between; gap: 10px; padding-top: 6px; }
.card-foot a { font-size: 0.86rem; font-weight: 700; text-decoration: none; color: var(--card-accent, var(--accent)); }
.card-foot a:hover { text-decoration: underline; }

/* Subpage Styles */
.sub-hero { padding: 48px 0 28px; }
.crumb { font-size: 0.86rem; color: var(--muted); margin-bottom: 14px; }
.crumb a { color: var(--accent); text-decoration: none; }
.demo-stage {
  margin: 24px 0 32px; border-radius: 20px; overflow: hidden;
  border: 1px solid var(--border); background: #070b14;
  box-shadow: 0 24px 60px rgba(0,0,0,0.55);
}
.demo-stage img, .demo-stage video { width: 100%; display: block; max-height: 560px; object-fit: contain; background: #050811; }
.two-col { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 22px; margin: 28px 0; }
@media (max-width: 820px) { .two-col { grid-template-columns: 1fr; } }
.panel { padding: 22px; border-radius: 18px; background: var(--surface); border: 1px solid var(--border); backdrop-filter: blur(12px); }
.panel h2 { margin: 0 0 14px; font-size: 1.15rem; }
.spec-table { width: 100%; border-collapse: collapse; font-size: 0.9rem; }
.spec-table td { padding: 9px 0; border-bottom: 1px solid var(--border); }
.spec-table td:first-child { color: var(--muted); font-weight: 600; width: 36%; }
.code-box {
  position: relative; padding: 14px; border-radius: 12px; background: #050811;
  border: 1px solid var(--border); font-family: ui-monospace, monospace; font-size: 0.82rem;
  color: #e2e8f0; overflow-x: auto; white-space: pre;
}
.copy-btn {
  margin-top: 10px; padding: 8px 14px; border-radius: 10px; border: 1px solid var(--border);
  background: rgba(56, 189, 248, 0.15); color: var(--accent); font-weight: 700; cursor: pointer;
}
.copy-btn:hover { background: rgba(56, 189, 248, 0.25); }
.shot-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; margin-top: 16px; }
@media (max-width: 720px) { .shot-grid { grid-template-columns: 1fr; } }
.shot {
  border-radius: 14px; overflow: hidden; border: 1px solid var(--border); background: #070b14; cursor: pointer;
  transition: transform .2s ease, border-color .2s ease;
}
.shot:hover { transform: translateY(-3px); border-color: var(--accent); }
.shot img { width: 100%; display: block; aspect-ratio: 16 / 10; object-fit: cover; }
.shot figcaption { padding: 10px 14px; font-size: 0.84rem; color: var(--muted); font-weight: 600; }

/* Modal Lightbox */
.modal {
  position: fixed; inset: 0; z-index: 100; display: none; align-items: center; justify-content: center;
  background: rgba(3, 6, 14, 0.88); backdrop-filter: blur(10px); padding: 24px;
}
.modal.open { display: flex; }
.modal-box {
  position: relative; max-width: 1040px; width: 100%; border-radius: 20px; overflow: hidden;
  background: #0a1020; border: 1px solid var(--border-bright); box-shadow: 0 30px 90px rgba(0,0,0,0.8);
}
.modal-bar { display: flex; align-items: center; justify-content: space-between; padding: 14px 18px; border-bottom: 1px solid var(--border); }
.modal-close { background: none; border: 1px solid var(--border); color: var(--text); border-radius: 8px; padding: 4px 12px; cursor: pointer; font-weight: 700; }
.modal-content img, .modal-content video { width: 100%; max-height: 76vh; object-fit: contain; display: block; background: #050811; }

/* Scroll reveal */
.reveal { opacity: 0; transform: translateY(18px); transition: opacity .55s ease, transform .55s ease; }
.reveal.in { opacity: 1; transform: translateY(0); }

footer {
  margin-top: 64px; padding-top: 26px; border-top: 1px solid var(--border);
  display: flex; justify-content: space-between; flex-wrap: wrap; gap: 12px;
  font-size: 0.86rem; color: var(--muted);
}
footer a { color: var(--accent); text-decoration: none; }
"""

JS = """
(function() {
  // 1. Interactive Constellation Canvas
  const canvas = document.getElementById('bg-canvas');
  if (canvas) {
    const ctx = canvas.getContext('2d');
    let w, h, pts = [];
    const mouse = { x: -9999, y: -9999 };
    function resize() {
      w = canvas.width = window.innerWidth;
      h = canvas.height = window.innerHeight;
      const n = Math.min(68, Math.max(28, Math.floor((w * h) / 24000)));
      pts = Array.from({ length: n }, () => ({
        x: Math.random() * w, y: Math.random() * h,
        vx: (Math.random() - 0.5) * 0.42, vy: (Math.random() - 0.5) * 0.42,
        r: Math.random() * 1.6 + 0.8
      }));
    }
    window.addEventListener('resize', resize);
    window.addEventListener('mousemove', e => { mouse.x = e.clientX; mouse.y = e.clientY; });
    resize();
    function tick() {
      ctx.clearRect(0, 0, w, h);
      for (let i = 0; i < pts.length; i++) {
        const p = pts[i];
        p.x += p.vx; p.y += p.vy;
        if (p.x < 0 || p.x > w) p.vx *= -1;
        if (p.y < 0 || p.y > h) p.vy *= -1;
        ctx.fillStyle = 'rgba(148,163,184,0.45)';
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2); ctx.fill();
        for (let j = i + 1; j < pts.length; j++) {
          const q = pts[j];
          const dx = p.x - q.x, dy = p.y - q.y, d = Math.hypot(dx, dy);
          if (d < 130) {
            ctx.strokeStyle = `rgba(56,189,248,${(1 - d / 130) * 0.16})`;
            ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke();
          }
        }
        const md = Math.hypot(p.x - mouse.x, p.y - mouse.y);
        if (md < 170) {
          ctx.strokeStyle = `rgba(236,72,153,${(1 - md / 170) * 0.28})`;
          ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(mouse.x, mouse.y); ctx.stroke();
        }
      }
      requestAnimationFrame(tick);
    }
    tick();
  }

  // 2. Typing Tagline
  const typ = document.getElementById('type-target');
  if (typ) {
    const phrases = [
      'C++23 Windows Systems · Zero Electron Bloat',
      'User-Space Sing-box Routing · 0 Kernel Drivers',
      '46.7 ms Ring-0 NTAPI Trim · Kernel Leak Hunter',
      '32 MiB Fair-Share TDLib · 200 Mbps Parallel Uploads',
      '6-Model Offline Japanese OCR · 0 MB VRAM'
    ];
    let pi = 0, ci = 0, del = false;
    function step() {
      const s = phrases[pi];
      typ.textContent = del ? s.slice(0, --ci) : s.slice(0, ++ci);
      if (!del && ci === s.length) { del = true; setTimeout(step, 2000); return; }
      if (del && ci === 0) { del = false; pi = (pi + 1) % phrases.length; }
      setTimeout(step, del ? 24 : 46);
    }
    step();
  }

  // 3. 3D Tilt + Radial Spotlight on Cards
  document.querySelectorAll('.card').forEach(card => {
    card.addEventListener('mousemove', e => {
      const r = card.getBoundingClientRect();
      const x = e.clientX - r.left, y = e.clientY - r.top;
      card.style.setProperty('--mx', x + 'px');
      card.style.setProperty('--my', y + 'px');
      const rx = ((y / r.height) - 0.5) * -5;
      const ry = ((x / r.width) - 0.5) * 5;
      card.style.transform = `perspective(900px) rotateX(${rx}deg) rotateY(${ry}deg) translateY(-4px)`;
    });
    card.addEventListener('mouseleave', () => { card.style.transform = ''; });
  });

  // 4. Filter Pills + Instant Search
  const pills = document.querySelectorAll('.pill');
  const search = document.getElementById('repo-search');
  const cards = document.querySelectorAll('.card[data-cat]');
  let activeCat = 'all';
  function applyFilter() {
    const q = (search ? search.value : '').trim().toLowerCase();
    cards.forEach(c => {
      const catOk = activeCat === 'all' || c.dataset.cat === activeCat;
      const txtOk = !q || c.dataset.search.includes(q);
      c.classList.toggle('hidden', !(catOk && txtOk));
    });
  }
  pills.forEach(p => p.addEventListener('click', () => {
    pills.forEach(x => x.classList.remove('active'));
    p.classList.add('active');
    activeCat = p.dataset.filter;
    applyFilter();
  }));
  if (search) {
    search.addEventListener('input', applyFilter);
    window.addEventListener('keydown', e => {
      if (e.key === '/' && document.activeElement !== search) { e.preventDefault(); search.focus(); }
    });
  }

  // 5. Lightbox / Video Modal
  const modal = document.getElementById('media-modal');
  const modalTitle = document.getElementById('modal-title');
  const modalContent = document.getElementById('modal-content');
  function openMedia(title, src, isVideo) {
    if (!modal) return;
    modalTitle.textContent = title;
    modalContent.innerHTML = isVideo
      ? `<video src="${src}" controls autoplay loop playsinline></video>`
      : `<img src="${src}" alt="${title}" />`;
    modal.classList.add('open');
  }
  document.querySelectorAll('[data-media-src]').forEach(el => {
    el.addEventListener('click', () => openMedia(el.dataset.mediaTitle || 'Preview', el.dataset.mediaSrc, el.dataset.mediaType === 'video'));
  });
  if (modal) {
    modal.addEventListener('click', e => { if (e.target === modal || e.target.classList.contains('modal-close')) { modal.classList.remove('open'); modalContent.innerHTML = ''; } });
    window.addEventListener('keydown', e => { if (e.key === 'Escape') { modal.classList.remove('open'); modalContent.innerHTML = ''; } });
  }

  // 6. Scroll Reveal
  const io = new IntersectionObserver(entries => {
    entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
  }, { threshold: 0.08 });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));

  // 7. Copy PowerShell Installer
  document.querySelectorAll('.copy-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const code = document.getElementById(btn.dataset.target);
      if (code && navigator.clipboard) {
        navigator.clipboard.writeText(code.textContent.trim()).then(() => {
          const old = btn.textContent;
          btn.textContent = 'Copied to clipboard ✓';
          setTimeout(() => btn.textContent = old, 1800);
        });
      }
    });
  });
})();
"""


def fetch_repos():
    st, data = gh_get(f"/users/{OWNER}/repos?per_page=100&sort=updated&type=owner")
    if st != 200 or not isinstance(data, list):
        return []
    repos = []
    for r in data:
        name = r.get("name", "")
        if r.get("private") or r.get("fork") or name in EXCLUDE_FROM_PROJECTS:
            continue
        st_rel, rel = gh_get(f"/repos/{OWNER}/{name}/releases/latest")
        r["latest_tag"] = rel.get("tag_name") if st_rel == 200 and isinstance(rel, dict) else ""
        r["latest_url"] = rel.get("html_url") if st_rel == 200 and isinstance(rel, dict) else f"https://github.com/{OWNER}/{name}/releases"
        repos.append(r)
    # Order curated flagship projects first
    order = list(PROJECT_META.keys())
    repos.sort(key=lambda r: (order.index(r["name"]) if r["name"] in order else 999, r["name"]))
    return repos


def render_nav() -> str:
    return f"""  <nav class="nav">
    <a class="brand" href="/">
      <img src="/favicon.svg" alt="Logo" />
      <span>{OWNER}</span>
    </a>
    <div class="nav-links">
      <a href="/#projects">Projects</a>
      <a href="/sitemap.xml">Sitemap</a>
      <a href="/llms.txt">llms.txt</a>
      <a class="nav-cta" href="https://github.com/{OWNER}" target="_blank" rel="noopener">GitHub ↗</a>
    </div>
  </nav>"""


def render_modal() -> str:
    return """  <div id="media-modal" class="modal" role="dialog" aria-modal="true">
    <div class="modal-box">
      <div class="modal-bar">
        <strong id="modal-title">Live Preview</strong>
        <button class="modal-close" type="button">Close ✕</button>
      </div>
      <div id="modal-content" class="modal-content"></div>
    </div>
  </div>"""


def render_index(repos, g_verify, b_verify) -> str:
    verify_tags = []
    if g_verify:
        verify_tags.append(f'  <meta name="google-site-verification" content="{esc(g_verify)}" />')
    if b_verify:
        verify_tags.append(f'  <meta name="msvalidate.01" content="{esc(b_verify)}" />')
    verify_block = "\n".join(verify_tags)

    person_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "Person",
        "name": OWNER,
        "url": SITE_URL,
        "sameAs": [f"https://github.com/{OWNER}"],
        "jobTitle": "Windows Systems & C++23 Engineer",
    }, ensure_ascii=False)

    cards_html = []
    for r in repos:
        name = r["name"]
        m = PROJECT_META.get(name, {})
        short = m.get("short", name)
        cat = m.get("category", "systems")
        accent = m.get("accent", "#38bdf8")
        badge = m.get("badge", r.get("language") or "C++23")
        metric = m.get("metric", r.get("language") or "Open Source")
        demo = m.get("demo", "/og-cover.png")
        video = m.get("video")
        desc = r.get("description") or "Open-source Windows utility."
        ver = r.get("latest_tag") or "latest"
        search_blob = f"{name} {short} {desc} {cat} {metric} {' '.join(r.get('topics') or [])}".lower()
        media_type = "video" if video else "image"
        media_src = video or demo
        play_label = "▶ Play MP4 Video" if video else "▶ Live Demo"

        cards_html.append(f"""      <article class="card reveal" data-cat="{esc(cat)}" data-search="{esc(search_blob)}" style="--card-accent:{esc(accent)}">
        <div class="card-media" data-media-src="{esc(media_src)}" data-media-type="{media_type}" data-media-title="{esc(short)} — Live Demo">
          <img src="{esc(demo)}" alt="{esc(short)} demo" loading="lazy" />
          <span class="media-badge">{esc(badge)}</span>
          <span class="play-chip">{play_label}</span>
        </div>
        <div class="card-body">
          <div class="card-head">
            <h3 class="card-title"><a href="/projects/{esc(name)}/">{esc(short)}</a></h3>
            <span class="ver">{esc(ver)}</span>
          </div>
          <p class="card-desc">{esc(desc)}</p>
          <div class="card-metric">{esc(metric)}</div>
          <div class="card-foot">
            <a href="/projects/{esc(name)}/">Explore Details →</a>
            <a href="{esc(r['latest_url'])}" target="_blank" rel="noopener">Download ↗</a>
          </div>
        </div>
      </article>""")

    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{OWNER} — Native C++23 Windows Systems &amp; Networking Tools</title>
  <meta name="description" content="Portable, zero-bloat C++23 Windows systems utilities, user-space proxy routers, offline Japanese OCR, and live benchmarks by {OWNER}." />
  <link rel="canonical" href="{SITE_URL}/" />
{favicon_links()}
{verify_block}
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{OWNER} — Native C++23 Windows Systems Tools" />
  <meta property="og:description" content="Portable C++23 Windows utilities, user-space networking, Ring-0 RAM cleaning, and live demos." />
  <meta property="og:url" content="{SITE_URL}/" />
  <meta property="og:image" content="{SITE_URL}/og-cover.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">{person_ld}</script>
  <style>{CSS}</style>
</head>
<body>
  <canvas id="bg-canvas"></canvas>
  <div class="aurora"></div>
{render_nav()}
  <main class="shell">
    <section class="hero">
      <span class="eyebrow"><span class="pulse-dot"></span> Open-Source Windows C++23 Engineering</span>
      <h1>Fast, zero-bloat native tools built for real Windows workloads.</h1>
      <p class="hero-sub">Portable Win64 binaries with zero Electron overhead, zero custom kernel drivers where user-space wins, and live measured benchmarks.</p>
      <div class="type-line"><span id="type-target">C++23 Windows Systems · Zero Electron Bloat</span><span class="cursor"></span></div>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#projects">Explore {len(repos)} Projects ↓</a>
        <a class="btn btn-ghost" href="https://github.com/{OWNER}" target="_blank" rel="noopener">GitHub Profile ↗</a>
      </div>

      <div class="stats reveal">
        <div class="stat"><div class="stat-val">{len(repos)}</div><div class="stat-lbl">Public Repositories</div></div>
        <div class="stat"><div class="stat-val">2.1 MB</div><div class="stat-lbl">Min Idle Footprint</div></div>
        <div class="stat"><div class="stat-val">46.7 ms</div><div class="stat-lbl">Parallel RAM Trim</div></div>
        <div class="stat"><div class="stat-val">0</div><div class="stat-lbl">Telemetry / Electron</div></div>
      </div>
    </section>

    <section id="projects">
      <div class="toolbar">
        <div class="pills">
          <button class="pill active" data-filter="all" type="button">All ({len(repos)})</button>
          <button class="pill" data-filter="networking" type="button">Networking</button>
          <button class="pill" data-filter="systems" type="button">Systems</button>
          <button class="pill" data-filter="media" type="button">Media &amp; OCR</button>
          <button class="pill" data-filter="lab" type="button">Dev Lab</button>
        </div>
        <input id="repo-search" class="search" type="search" placeholder="Filter projects... (press /)" aria-label="Filter projects" />
      </div>
      <div class="grid">
{chr(10).join(cards_html)}
      </div>
    </section>

    <footer>
      <span>© {today[:4]} {OWNER} · Built automatically from live GitHub releases ({today})</span>
      <span><a href="/sitemap.xml">sitemap.xml</a> · <a href="/robots.txt">robots.txt</a> · <a href="/llms.txt">llms.txt</a></span>
    </footer>
  </main>
{render_modal()}
  <script>{JS}</script>
</body>
</html>
"""


def render_project_page(r) -> str:
    name = r["name"]
    m = PROJECT_META.get(name, {})
    short = m.get("short", name)
    accent = m.get("accent", "#38bdf8")
    desc = r.get("description") or "Open-source Windows utility."
    ver = r.get("latest_tag") or "latest"
    demo = m.get("demo", "/og-cover.png")
    video = m.get("video")
    og_img = m.get("og", f"{SITE_URL}/og-cover.png")
    shots = m.get("shots", [])
    specs = m.get("specs", [("Language", r.get("language") or "C++23"), ("License", (r.get("license") or {}).get("spdx_id", "MIT"))])

    ps_cmd = (
        f'$r = Invoke-RestMethod "https://api.github.com/repos/{OWNER}/{name}/releases/latest"\n'
        f'$a = $r.assets | Where-Object {{ $_.name -like "*.zip" }} | Select-Object -First 1\n'
        f'Invoke-WebRequest $a.browser_download_url -OutFile "$env:TEMP\\{name}.zip"\n'
        f'Expand-Archive "$env:TEMP\\{name}.zip" "$env:LOCALAPPDATA\\{name}" -Force'
    )

    sw_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": short,
        "operatingSystem": "Windows 10, Windows 11",
        "applicationCategory": "UtilitiesApplication",
        "softwareVersion": ver,
        "url": f"{SITE_URL}/projects/{name}/",
        "downloadUrl": r["latest_url"],
        "description": desc,
        "author": {"@type": "Person", "name": OWNER},
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }, ensure_ascii=False)

    bc_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
            {"@type": "ListItem", "position": 2, "name": short, "item": f"{SITE_URL}/projects/{name}/"},
        ],
    }, ensure_ascii=False)

    stage_media = (
        f'<video src="{esc(video)}" poster="{esc(demo)}" controls autoplay muted loop playsinline></video>'
        if video else
        f'<img src="{esc(demo)}" alt="{esc(short)} live demo" />'
    )

    spec_rows = "\n".join(f"          <tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>" for k, v in specs)
    shot_cards = "\n".join(
        f'        <figure class="shot" data-media-src="{esc(url)}" data-media-type="image" data-media-title="{esc(short)} — {esc(cap)}"><img src="{esc(url)}" alt="{esc(cap)}" loading="lazy" /><figcaption>{esc(cap)}</figcaption></figure>'
        for cap, url in shots
    )
    gallery_block = f"""    <section class="reveal">
      <h2>Live Windows Captures</h2>
      <div class="shot-grid">
{shot_cards}
      </div>
    </section>""" if shots else ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(short)} ({esc(ver)}) — {OWNER}</title>
  <meta name="description" content="{esc(desc)}" />
  <link rel="canonical" href="{SITE_URL}/projects/{esc(name)}/" />
{favicon_links()}
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{esc(short)} — {OWNER}" />
  <meta property="og:description" content="{esc(desc)}" />
  <meta property="og:url" content="{SITE_URL}/projects/{esc(name)}/" />
  <meta property="og:image" content="{esc(og_img)}" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">{sw_ld}</script>
  <script type="application/ld+json">{bc_ld}</script>
  <style>{CSS}</style>
</head>
<body>
  <canvas id="bg-canvas"></canvas>
  <div class="aurora"></div>
{render_nav()}
  <main class="shell">
    <section class="sub-hero">
      <div class="crumb"><a href="/">Home</a> / <span>{esc(short)}</span></div>
      <h1 style="text-align:left;margin:0 0 12px;font-size:clamp(2rem,4vw,3.1rem);">{esc(short)}</h1>
      <p style="max-width:760px;color:var(--muted);font-size:1.06rem;margin:0 0 22px;">{esc(desc)}</p>
      <div class="hero-actions" style="justify-content:flex-start;">
        <a class="btn btn-primary" style="background:{esc(accent)};color:#050811;" href="{esc(r['latest_url'])}" target="_blank" rel="noopener">Download {esc(ver)} ↗</a>
        <a class="btn btn-ghost" href="{esc(r['html_url'])}" target="_blank" rel="noopener">Source on GitHub ↗</a>
        <a class="btn btn-ghost" href="{esc(r['html_url'])}/tree/old-versions" target="_blank" rel="noopener">Old Versions</a>
      </div>
    </section>

    <div class="demo-stage reveal">
      {stage_media}
    </div>

    <div class="two-col reveal">
      <div class="panel">
        <h2>Key Specifications</h2>
        <table class="spec-table">
{spec_rows}
        </table>
      </div>
      <div class="panel">
        <h2>Quick PowerShell Install</h2>
        <div id="ps-install" class="code-box">{esc(ps_cmd)}</div>
        <button class="copy-btn" type="button" data-target="ps-install">Copy Installer Command</button>
      </div>
    </div>

{gallery_block}

    <footer>
      <span><a href="/">← Back to all projects</a></span>
      <span><a href="{esc(r['html_url'])}" target="_blank" rel="noopener">GitHub Repository ↗</a></span>
    </footer>
  </main>
{render_modal()}
  <script>{JS}</script>
</body>
</html>
"""


def main():
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Copy favicons & og-cover to _site root
    if ASSETS_SRC.exists():
        for f in ASSETS_SRC.iterdir():
            if f.is_file():
                shutil.copy2(f, OUT_DIR / f.name)

    repos = fetch_repos()
    g_verify = os.environ.get("GOOGLE_SITE_VERIFICATION", "").strip()
    b_verify = os.environ.get("BING_SITE_VERIFICATION", "").strip()
    indexnow_key = os.environ.get("INDEXNOW_KEY", "").strip()

    # 1. Homepage
    (OUT_DIR / "index.html").write_text(render_index(repos, g_verify, b_verify), encoding="utf-8")

    # 2. Per-repo pages
    urls = [(f"{SITE_URL}/", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"))]
    for r in repos:
        pdir = OUT_DIR / "projects" / r["name"]
        pdir.mkdir(parents=True, exist_ok=True)
        (pdir / "index.html").write_text(render_project_page(r), encoding="utf-8")
        urls.append((f"{SITE_URL}/projects/{r['name']}/", short_date(r.get("pushed_at", ""))))

    # 3. sitemap.xml
    sm_entries = "\n".join(
        f"  <url>\n    <loc>{esc(u)}</loc>\n    <lastmod>{d}</lastmod>\n  </url>"
        for u, d in urls
    )
    sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm_entries}\n</urlset>\n'
    (OUT_DIR / "sitemap.xml").write_text(sitemap, encoding="utf-8")

    # 4. robots.txt
    (OUT_DIR / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")

    # 5. llms.txt
    llms_lines = [
        f"# {OWNER}",
        f"> Native C++23 Windows systems utilities, user-space networking routers, and desktop tools.",
        "",
        "## Projects",
    ] + [
        f"- [{PROJECT_META.get(r['name'], {}).get('short', r['name'])}]({SITE_URL}/projects/{r['name']}/): {r.get('description') or ''}"
        for r in repos
    ]
    (OUT_DIR / "llms.txt").write_text("\n".join(llms_lines) + "\n", encoding="utf-8")

    # 6. IndexNow verification key file
    if indexnow_key:
        (OUT_DIR / f"{indexnow_key}.txt").write_text(indexnow_key + "\n", encoding="utf-8")

    print(f"Built _site with {len(repos)} projects, favicons, sitemap ({len(urls)} URLs), robots.txt, and llms.txt")


if __name__ == "__main__":
    main()
