#!/usr/bin/env python3
"""
MotionBanner Studio — Reusable HTML5 Canvas + Headless Chromium CDP -> Animated WebP / MP4 Engine
Renders deterministic, seamlessly looping 24-bit animated WebP banners for GitHub READMEs & websites.
Each repository, profile, or branch gets its own completely bespoke visual world & physics engine.
"""
import asyncio
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request

import websockets

WIDTH = 1200
HEIGHT = 320
FPS = 18
DURATION_SEC = 2.5
TOTAL_FRAMES = int(FPS * DURATION_SEC)  # 60 seamless frames

SCENES = [
    {
        "id": "profile",
        "repo": "ShinraBanshouNoRyuushin",
        "branch": "Master",
        "title": "ShinraBanshouNoRyuushin",
        "eyebrow": "森羅万象の龍神 · DRAGON GOD OF ALL CREATION",
        "subtitle": "Native C++23 Windows systems engineering, kernel-free networking & desktop craft.",
        "pills": ["C++23 · Win32", "Zero Electron", "11 Managed Repos"],
        "theme": "celestial_dragon",
    },
    {
        "id": "portfolio",
        "repo": "ShinraBanshouNoRyuushin.github.io",
        "branch": "Master",
        "title": "Interactive Software Hub",
        "eyebrow": "SHINRABANSHOUNORYUUSHIN.GITHUB.IO",
        "subtitle": "Live benchmarks, release downloads, interactive demos & automated IndexNow SEO.",
        "pills": ["GitHub Pages", "Live Demos", "Zero-Warning CI"],
        "theme": "synthwave_grid",
    },
    {
        "id": "virus",
        "repo": "Versatile-Internet-Router-with-User-system-Stability-VIRUS",
        "branch": "Master",
        "title": "VIRUS Network Router",
        "eyebrow": "PROXIFIER PARITY · ZERO KERNEL DRIVER",
        "subtitle": "Per-app Windows proxy routing with Wintun, sing-box & built-in GreenDPI.",
        "pills": ["107 sing-box Params", "963 Unit Tests", "0 WFP Drivers"],
        "theme": "packet_topology",
    },
    {
        "id": "smm",
        "repo": "System-Memory-Manager",
        "branch": "Master",
        "title": "System Memory Manager",
        "eyebrow": "RING-0 NTAPI · TRUSTEDINSTALLER",
        "subtitle": "10-stage parallel RAM cleaner with zero-eviction exclusions & kernel leak diagnostics.",
        "pills": ["46.7 ms Parallel Trim", "0% Excluded Eviction", "8-Tab Win32 GUI"],
        "theme": "ram_defrag",
    },
    {
        "id": "void",
        "repo": "Volume-Optimization-and-Inline-Densifier-VOID",
        "branch": "Master",
        "title": "VOID Inline Densifier",
        "eyebrow": "NTFS COMPACTOS · DIRECT WOF API",
        "subtitle": "Transparent filesystem compression with live reclaim telemetry & privilege tri-slider.",
        "pills": ["LZX / XPRESS16K", "User | SYSTEM | TI", "Zero Bloat"],
        "theme": "gravity_compress",
    },
    {
        "id": "somethinggram",
        "repo": "Somethinggram",
        "branch": "Master",
        "title": "Somethinggram",
        "eyebrow": "PATCHED TDLIB v1.8.71 · FAIR-SHARE 32 MiB",
        "subtitle": "8-way parallel Telegram uploader & desktop media streamer with split SOCKS5 routing.",
        "pills": ["8-Lane Parallel", "32 MiB Fair-Share", "Zero-Port IPC"],
        "theme": "parallel_lanes",
    },
    {
        "id": "wir",
        "repo": "Windows-Instant-Replay",
        "branch": "Master",
        "title": "Windows Instant Replay",
        "eyebrow": "PURE NATIVE C++23 · ZERO HTTP SOCKETS",
        "subtitle": "Always-on circular RAM/disk capture, WASAPI loopback & Cyberpunk 2.5D HUD.",
        "pills": ["0.08 MB Trimmed RAM", "140 Settings", "Zero Browser"],
        "theme": "cyberpunk_hud",
    },
    {
        "id": "yomitan",
        "repo": "Yomitan-Desktop",
        "branch": "master",
        "title": "YomiTanDesktop",
        "eyebrow": "OFFLINE 6-MODEL NEURAL OCR · 0 MB VRAM",
        "subtitle": "System-wide Japanese hover dictionary with Real-ESRGAN x4 upscaling & furigana lookup.",
        "pills": ["6 Offline OCR Models", "Yomitan 26.11", "CPU ONNX"],
        "theme": "kanji_ocr",
    },
    {
        "id": "greendpi",
        "repo": "GreenDPI-Circumvention",
        "branch": "Master",
        "title": "GreenDPI Circumvention",
        "eyebrow": "POST-QUANTUM TLS 1.3 · SNI MIDPOINT SPLIT",
        "subtitle": "Persistent Wintun virtual adapter & surgical 3-segment DPI bypass with TCP/53 DoH.",
        "pills": ["3-Segment SNI Split", "Zero System Proxy", "Wintun + DoH"],
        "theme": "dpi_shield",
    },
    {
        "id": "devlab_master",
        "repo": "Application-Development-Laboratory-Repository",
        "branch": "Master",
        "title": "Application Dev Lab",
        "eyebrow": "ISOLATED PER-BRANCH SANDBOX · LBBDSA",
        "subtitle": "Multi-project prototyping laboratory with dedicated project branches & VM verification.",
        "pills": ["Branch Isolation", "Per-Branch Archives", "Windows/Linux CI"],
        "theme": "blueprint_scope",
    },
    {
        "id": "devlab_nyaasi",
        "repo": "Application-Development-Laboratory-Repository",
        "branch": "qbittorrent-nyaasi-anilist",
        "title": "Nyaa.si × AniList Plugin",
        "eyebrow": "QBITTORRENT SEARCH ENGINE · WEBVIEW2 HOST",
        "subtitle": "AniList-scored torrent search with tier badges, watch-progress tags & native control center.",
        "pills": ["nyaasi.py v4.1", "294 KB C++20 Host", "Live AniList Sync"],
        "theme": "anime_stream",
    },
    {
        "id": "devlab_pyreplay",
        "repo": "Application-Development-Laboratory-Repository",
        "branch": "python-instant-replay",
        "title": "Python Instant Replay",
        "eyebrow": "LEGACY PROTOTYPE BRANCH · ARCHIVE",
        "subtitle": "Original Python + FFmpeg circular replay prototype that evolved into C++23 Instant Replay.",
        "pills": ["Python 3 + FFmpeg", "8 Archived Versions", "Predecessor Build"],
        "theme": "retro_filmstrip",
    },
]

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body { width: 1200px; height: 320px; overflow: hidden; background: #070911; }
  canvas { display: block; width: 1200px; height: 320px; }
</style>
</head>
<body>
<canvas id="c" width="1200" height="320"></canvas>
<script>
(() => {
const CFG = __CONFIG_JSON__;
const canvas = document.getElementById('c');
const ctx = canvas.getContext('2d');
const W = 1200, H = 320;
const TAU = Math.PI * 2;

function rng(seed) {
  let s = seed >>> 0;
  return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
}

function roundRect(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.lineTo(x + w - r, y);
  ctx.quadraticCurveTo(x + w, y, x + w, y + r);
  ctx.lineTo(x + w, y + h - r);
  ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  ctx.lineTo(x + r, y + h);
  ctx.quadraticCurveTo(x, y + h, x, y + h - r);
  ctx.lineTo(x, y + r);
  ctx.quadraticCurveTo(x, y, x + r, y);
  ctx.closePath();
}

function drawTypography(p, accent, accent2, textAlign='left') {
  const x0 = textAlign === 'center' ? W / 2 : 58;
  ctx.save();
  ctx.textAlign = textAlign;
  ctx.textBaseline = 'alphabetic';

  // Soft dark readability scrim on left
  if (textAlign === 'left') {
    const scrim = ctx.createLinearGradient(0, 0, 760, 0);
    scrim.addColorStop(0, 'rgba(6, 9, 18, 0.84)');
    scrim.addColorStop(0.78, 'rgba(6, 9, 18, 0.52)');
    scrim.addColorStop(1, 'rgba(6, 9, 18, 0.0)');
    ctx.fillStyle = scrim;
    ctx.fillRect(0, 0, 780, H);
  }

  // Eyebrow dot + label
  const pulse = 0.65 + 0.35 * Math.sin(p * TAU);
  ctx.font = '700 13px "DejaVu Sans", "Liberation Sans", sans-serif';
  if (textAlign === 'left') {
    ctx.fillStyle = accent;
    ctx.shadowColor = accent;
    ctx.shadowBlur = 12 * pulse;
    ctx.beginPath();
    ctx.arc(x0 + 5, 72, 4.5, 0, TAU);
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.fillStyle = accent;
    ctx.fillText(CFG.eyebrow, x0 + 18, 77);
  } else {
    ctx.fillStyle = accent;
    ctx.fillText(CFG.eyebrow, x0, 76);
  }

  // Main Title with subtle gradient (clamped to 585px so zero overlap with right-side animation)
  ctx.font = '800 46px "DejaVu Sans", "Liberation Sans", sans-serif';
  const tg = ctx.createLinearGradient(x0, 95, x0 + 540, 150);
  tg.addColorStop(0, '#ffffff');
  tg.addColorStop(0.75, '#f1f5f9');
  tg.addColorStop(1, accent2);
  ctx.fillStyle = tg;
  ctx.shadowColor = 'rgba(0,0,0,0.55)';
  ctx.shadowBlur = 18;
  ctx.fillText(CFG.title, x0, 132, 585);
  ctx.shadowBlur = 0;

  // Subtitle with clean automatic word-wrap at 585px
  ctx.font = '400 16.5px "DejaVu Sans", "Liberation Sans", sans-serif';
  ctx.fillStyle = '#cbd5e1';
  const words = CFG.subtitle.split(' ');
  const lines = [];
  let cur = '';
  for (const w of words) {
    const test = cur ? cur + ' ' + w : w;
    if (ctx.measureText(test).width > 585 && cur) { lines.push(cur); cur = w; }
    else { cur = test; }
  }
  if (cur) lines.push(cur);
  lines.slice(0, 2).forEach((ln, idx) => ctx.fillText(ln, x0, 168 + idx * 24));

  // Feature pills
  ctx.font = '600 13px "DejaVu Sans Mono", "Liberation Mono", monospace';
  let px = x0;
  const pillY = lines.length > 1 ? 228 : 210;
  for (let i = 0; i < CFG.pills.length; i++) {
    const label = CFG.pills[i];
    const tw = ctx.measureText(label).width;
    const pw = tw + 26;
    const ph = 32;
    const py = pillY;
    roundRect(ctx, px, py, pw, ph, 9);
    ctx.fillStyle = 'rgba(15, 23, 42, 0.78)';
    ctx.fill();
    ctx.lineWidth = i === 0 ? 1.5 : 1.25;
    ctx.strokeStyle = i === 0 ? accent : 'rgba(148, 163, 184, 0.35)';
    if (i === 0) { ctx.shadowColor = accent; ctx.shadowBlur = 8 * pulse; }
    ctx.stroke();
    ctx.shadowBlur = 0;
    ctx.fillStyle = i === 0 ? '#ffffff' : '#e2e8f0';
    ctx.fillText(label, px + 13, py + 20.5);
    px += pw + 12;
  }

  // Animated Glowing Perimeter Border (multi-pass rotating conic aura + dual-head traveling laser comets)
  const bx = 5, by = 5, bw = W - 10, bh = H - 10, br = 18;
  const perim = 2 * (bw + bh - 4 * br) + TAU * br;
  const breath = 0.72 + 0.28 * Math.sin(p * TAU);
  const angle = p * TAU;

  // Rotating conic gradient for continuous luminous sweep around all 4 edges
  const conic = ctx.createConicGradient(angle, W / 2, H / 2);
  conic.addColorStop(0.00, accent);
  conic.addColorStop(0.12, '#ffffff');
  conic.addColorStop(0.24, accent2);
  conic.addColorStop(0.42, 'rgba(148, 163, 184, 0.18)');
  conic.addColorStop(0.50, accent2);
  conic.addColorStop(0.62, '#ffffff');
  conic.addColorStop(0.74, accent);
  conic.addColorStop(0.92, 'rgba(148, 163, 184, 0.18)');
  conic.addColorStop(1.00, accent);

  // Pass 1: Wide outer neon bloom aura
  ctx.save();
  roundRect(ctx, bx, by, bw, bh, br);
  ctx.lineWidth = 6.5;
  ctx.globalAlpha = 0.42 * breath;
  ctx.strokeStyle = conic;
  ctx.shadowColor = accent;
  ctx.shadowBlur = 18 * breath;
  ctx.stroke();
  ctx.restore();

  // Pass 2: Secondary counter-glow bloom
  ctx.save();
  roundRect(ctx, bx, by, bw, bh, br);
  ctx.lineWidth = 3.2;
  ctx.globalAlpha = 0.85;
  ctx.strokeStyle = conic;
  ctx.shadowColor = accent2;
  ctx.shadowBlur = 10;
  ctx.stroke();
  ctx.restore();

  // Pass 3: Dual-head traveling luminous energy comets along exact rounded-rect perimeter
  ctx.save();
  roundRect(ctx, bx, by, bw, bh, br);
  ctx.lineWidth = 2.6;
  ctx.lineCap = 'round';
  ctx.setLineDash([165, perim / 2 - 165]);
  ctx.lineDashOffset = -p * perim;
  ctx.strokeStyle = '#ffffff';
  ctx.shadowColor = accent;
  ctx.shadowBlur = 16;
  ctx.globalAlpha = 0.95;
  ctx.stroke();

  // Secondary offset comet head in accent2
  ctx.lineWidth = 2.0;
  ctx.setLineDash([110, perim / 2 - 110]);
  ctx.lineDashOffset = -(p * perim + perim * 0.25);
  ctx.strokeStyle = accent2;
  ctx.shadowColor = accent2;
  ctx.shadowBlur = 14;
  ctx.globalAlpha = 0.85;
  ctx.stroke();
  ctx.restore();

  // Pass 4: Crisp inner hairline highlight
  ctx.save();
  roundRect(ctx, bx + 2, by + 2, bw - 4, bh - 4, br - 2);
  ctx.lineWidth = 0.9;
  ctx.globalAlpha = 0.35;
  ctx.strokeStyle = conic;
  ctx.stroke();
  ctx.restore();

  ctx.restore();
}

// Precompute deterministic random datasets per theme
const R = rng(CFG.id.split('').reduce((a, c) => a * 31 + c.charCodeAt(0), 7));
const STARS = Array.from({length: 75}, () => ({
  x: R() * W, y: R() * H, r: 0.8 + R() * 2.1, vx: (R() - 0.5) * 18, vy: (R() - 0.5) * 10, ph: R() * TAU
}));
const BLOCKS = Array.from({length: 120}, (_, i) => ({
  col: i % 20, row: Math.floor(i / 20), load: R(), keep: R() < 0.16
}));
const CUBES = Array.from({length: 28}, () => ({
  ang: R() * TAU, dist: 65 + R() * 145, size: 10 + R() * 18, speed: 1 + Math.floor(R() * 2), ph: R() * TAU
}));
const KANJI = ['森', '羅', '万', '象', '龍', '神', '読', '解', '析', '辞', '書', '漢', '字', '音', '訓', '語'];

window.renderFrame = function(p) {
  ctx.clearRect(0, 0, W, H);
  const t = CFG.theme;

  if (t === 'celestial_dragon') {
    // Deep indigo-gold cosmos + aurora ribbons + constellation + glowing dragon crest
    const bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, '#050714'); bg.addColorStop(0.55, '#0c1028'); bg.addColorStop(1, '#1a1033');
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);

    // Sweeping aurora wave
    for (let k = 0; k < 3; k++) {
      ctx.beginPath();
      for (let x = 0; x <= W; x += 20) {
        const y = 160 + Math.sin(x * 0.005 + p * TAU + k * 2.1) * 48 + Math.cos(x * 0.009 - p * TAU) * 20;
        if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = k === 0 ? 'rgba(250, 204, 21, 0.18)' : k === 1 ? 'rgba(139, 92, 246, 0.22)' : 'rgba(56, 189, 248, 0.15)';
      ctx.lineWidth = 28 - k * 6;
      ctx.stroke();
    }

    // Constellation stars & edges
    const pts = STARS.map(s => ({
      x: (s.x + Math.sin(p * TAU + s.ph) * 14 + W) % W,
      y: (s.y + Math.cos(p * TAU + s.ph) * 10 + H) % H,
      r: s.r, a: 0.45 + 0.55 * Math.sin(p * TAU + s.ph)
    }));
    ctx.lineWidth = 0.8;
    for (let i = 0; i < pts.length; i++) {
      for (let j = i + 1; j < pts.length; j++) {
        const dx = pts[i].x - pts[j].x, dy = pts[i].y - pts[j].y;
        const d = Math.hypot(dx, dy);
        if (d < 95) {
          ctx.strokeStyle = `rgba(196, 181, 253, ${(1 - d / 95) * 0.25})`;
          ctx.beginPath(); ctx.moveTo(pts[i].x, pts[i].y); ctx.lineTo(pts[j].x, pts[j].y); ctx.stroke();
        }
      }
    }
    for (const s of pts) {
      ctx.fillStyle = `rgba(254, 240, 138, ${s.a})`;
      ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, TAU); ctx.fill();
    }

    // Celestial Dragon Orbital Seal on right
    const cx = 985, cy = 160;
    const glow = ctx.createRadialGradient(cx, cy, 10, cx, cy, 135);
    glow.addColorStop(0, 'rgba(250, 204, 21, 0.35)');
    glow.addColorStop(0.5, 'rgba(139, 92, 246, 0.22)');
    glow.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = glow; ctx.beginPath(); ctx.arc(cx, cy, 135, 0, TAU); ctx.fill();

    // Orbiting dragon energy tails
    for (let ring = 0; ring < 2; ring++) {
      const rx = 105 - ring * 24, ry = 55 + ring * 26;
      ctx.save(); ctx.translate(cx, cy); ctx.rotate((ring === 0 ? 1 : -1) * p * TAU + ring * 0.8);
      ctx.strokeStyle = ring === 0 ? 'rgba(250, 204, 21, 0.7)' : 'rgba(167, 139, 250, 0.75)';
      ctx.lineWidth = 2.2;
      ctx.beginPath(); ctx.ellipse(0, 0, rx, ry, 0, 0, TAU); ctx.stroke();
      const ox = Math.cos(p * TAU * 2) * rx, oy = Math.sin(p * TAU * 2) * ry;
      ctx.fillStyle = '#fef08a'; ctx.shadowColor = '#facc15'; ctx.shadowBlur = 16;
      ctx.beginPath(); ctx.arc(ox, oy, 5.5, 0, TAU); ctx.fill();
      ctx.restore();
    }
    ctx.font = '700 44px "Noto Sans CJK JP", "DejaVu Sans", sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = 'rgba(254, 243, 199, 0.92)';
    ctx.shadowColor = '#f59e0b'; ctx.shadowBlur = 18;
    ctx.fillText('龍神', cx, cy + 2);
    ctx.shadowBlur = 0;

    drawTypography(p, '#facc15', '#c4b5fd');
  }

  else if (t === 'synthwave_grid') {
    // 3D perspective scrolling neon synthwave horizon + floating glass UI cards
    const bg = ctx.createLinearGradient(0, 0, 0, H);
    bg.addColorStop(0, '#0b061a'); bg.addColorStop(0.52, '#1d0d3a'); bg.addColorStop(1, '#090b18');
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);

    // Horizon sun
    const sx = 955, sy = 155;
    const sunG = ctx.createLinearGradient(sx, sy - 75, sx, sy + 75);
    sunG.addColorStop(0, '#fde047'); sunG.addColorStop(0.5, '#f43f5e'); sunG.addColorStop(1, '#ec4899');
    ctx.fillStyle = sunG; ctx.beginPath(); ctx.arc(sx, sy, 74, 0, TAU); ctx.fill();
    ctx.fillStyle = '#140a29';
    for (let i = 0; i < 6; i++) {
      const y = sy + 12 + i * 11 + (p * 11) % 11;
      ctx.fillRect(sx - 80, y, 160, 2 + i * 0.7);
    }

    // Perspective 3D grid floor
    const horizon = 175;
    ctx.strokeStyle = 'rgba(236, 72, 153, 0.42)';
    ctx.lineWidth = 1.2;
    for (let i = -14; i <= 14; i++) {
      ctx.beginPath();
      ctx.moveTo(W * 0.78 + i * 26, horizon);
      ctx.lineTo(W * 0.78 + i * 150, H);
      ctx.stroke();
    }
    for (let k = 0; k < 10; k++) {
      const f = ((k + p) / 10);
      const y = horizon + Math.pow(f, 2.2) * (H - horizon);
      ctx.strokeStyle = `rgba(34, 211, 238, ${0.15 + f * 0.55})`;
      ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke();
    }

    // Floating holographic mini-cards
    for (let i = 0; i < 3; i++) {
      const bx = 795 + i * 125;
      const by = 80 + Math.sin(p * TAU + i * 2.1) * 14 + (i % 2) * 32;
      roundRect(ctx, bx, by, 108, 64, 10);
      ctx.fillStyle = 'rgba(15, 23, 42, 0.75)'; ctx.fill();
      ctx.strokeStyle = i === 1 ? '#22d3ee' : '#ec4899'; ctx.lineWidth = 1.5; ctx.stroke();
      ctx.fillStyle = '#e2e8f0'; ctx.font = '700 11px "DejaVu Sans Mono", monospace';
      ctx.fillText(['VIRUS', 'SMM v9.5', 'VOID'][i], bx + 12, by + 24);
      ctx.fillStyle = '#22d3ee'; ctx.fillRect(bx + 12, by + 38, 65 + Math.sin(p * TAU + i) * 15, 6);
    }
    drawTypography(p, '#ec4899', '#22d3ee');
  }

  else if (t === 'packet_topology') {
    // Live Packet-Routing Topology Graph (Apps -> Wintun/sing-box Core -> DIRECT/PROXY/DoH)
    const bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, '#041014'); bg.addColorStop(1, '#081b1a');
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);

    // Subtle hex/circuit grid
    ctx.strokeStyle = 'rgba(16, 185, 129, 0.08)'; ctx.lineWidth = 1;
    for (let x = 0; x < W; x += 36) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
    for (let y = 0; y < H; y += 36) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }

    const srcs = [{x: 730, y: 75, l: 'APP'}, {x: 730, y: 160, l: 'GAME'}, {x: 730, y: 245, l: 'CLI'}];
    const core = {x: 920, y: 160};
    const dsts = [{x: 1120, y: 75, l: 'PROXY', c: '#10b981'}, {x: 1120, y: 160, l: 'DoH', c: '#38bdf8'}, {x: 1120, y: 245, l: 'DIRECT', c: '#f59e0b'}];

    // Draw Bezier routes + shooting packets
    srcs.forEach((s, i) => {
      ctx.strokeStyle = 'rgba(52, 211, 153, 0.35)'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(s.x, s.y); ctx.bezierCurveTo(820, s.y, 830, core.y, core.x, core.y); ctx.stroke();
      const u = (p + i * 0.33) % 1;
      const px = Math.pow(1-u,3)*s.x + 3*Math.pow(1-u,2)*u*820 + 3*(1-u)*u*u*830 + Math.pow(u,3)*core.x;
      const py = Math.pow(1-u,3)*s.y + 3*Math.pow(1-u,2)*u*s.y + 3*(1-u)*u*u*core.y + Math.pow(u,3)*core.y;
      ctx.fillStyle = '#34d399'; ctx.shadowColor = '#10b981'; ctx.shadowBlur = 14;
      ctx.beginPath(); ctx.arc(px, py, 5, 0, TAU); ctx.fill(); ctx.shadowBlur = 0;
    });
    dsts.forEach((d, i) => {
      ctx.strokeStyle = d.c + '66'; ctx.lineWidth = 2.2;
      ctx.beginPath(); ctx.moveTo(core.x, core.y); ctx.bezierCurveTo(1010, core.y, 1020, d.y, d.x, d.y); ctx.stroke();
      const u = (p + 0.5 + i * 0.28) % 1;
      const px = Math.pow(1-u,3)*core.x + 3*Math.pow(1-u,2)*u*1010 + 3*(1-u)*u*u*1020 + Math.pow(u,3)*d.x;
      const py = Math.pow(1-u,3)*core.y + 3*Math.pow(1-u,2)*u*core.y + 3*(1-u)*u*u*d.y + Math.pow(u,3)*d.y;
      ctx.fillStyle = d.c; ctx.shadowColor = d.c; ctx.shadowBlur = 14;
      ctx.beginPath(); ctx.arc(px, py, 5.5, 0, TAU); ctx.fill(); ctx.shadowBlur = 0;
    });

    // Nodes
    const drawNode = (x, y, label, col, r=24) => {
      ctx.fillStyle = '#061a1d'; ctx.strokeStyle = col; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#ecfdf5'; ctx.font = '700 10px "DejaVu Sans Mono", monospace';
      ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(label, x, y);
    };
    srcs.forEach(s => drawNode(s.x, s.y, s.l, '#6ee7b7', 22));
    dsts.forEach(d => drawNode(d.x, d.y, d.l, d.c, 25));
    // Core pulse
    ctx.strokeStyle = `rgba(16, 185, 129, ${0.45 * (1 - p)})`; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.arc(core.x, core.y, 34 + p * 26, 0, TAU); ctx.stroke();
    drawNode(core.x, core.y, 'WINTUN', '#10b981', 34);

    drawTypography(p, '#10b981', '#38bdf8');
  }

  else if (t === 'ram_defrag') {
    // Ring-0 RAM Block Heatgrid swept by blazing cyan purge scanline
    ctx.fillStyle = '#070b14'; ctx.fillRect(0, 0, W, H);
    const gx = 710, gy = 48, cw = 21, ch = 32, gap = 3;
    const scanX = gx + p * (20 * (cw + gap));

    for (const b of BLOCKS) {
      const bx = gx + b.col * (cw + gap);
      const by = gy + b.row * (ch + gap);
      const swept = bx < scanX;
      if (b.keep) {
        ctx.fillStyle = 'rgba(250, 204, 21, 0.85)'; // Excluded zero-trim shield
      } else if (swept) {
        ctx.fillStyle = 'rgba(6, 182, 212, 0.16)'; // Purged clean
      } else {
        ctx.fillStyle = b.load > 0.55 ? 'rgba(239, 68, 68, 0.72)' : 'rgba(249, 115, 22, 0.45)';
      }
      roundRect(ctx, bx, by, cw, ch, 4); ctx.fill();
    }
    // Laser scanline
    const lg = ctx.createLinearGradient(scanX - 30, 0, scanX + 6, 0);
    lg.addColorStop(0, 'rgba(34, 211, 238, 0)');
    lg.addColorStop(1, 'rgba(34, 211, 238, 0.85)');
    ctx.fillStyle = lg; ctx.fillRect(scanX - 30, gy - 8, 36, 6 * (ch + gap) + 14);
    ctx.fillStyle = '#67e8f9'; ctx.fillRect(scanX, gy - 10, 3, 6 * (ch + gap) + 18);

    // Live telemetry bar below grid
    const freed = Math.round(12 + p * 68);
    ctx.font = '700 12px "DejaVu Sans Mono", monospace';
    ctx.fillStyle = '#22d3ee';
    ctx.fillText(`RING-0 PURGE: ${freed}% RECLAIMED  ·  EXCLUDED SHIELD: 0% EVICTED`, gx, gy + 6 * (ch + gap) + 28);

    drawTypography(p, '#22d3ee', '#facc15');
  }

  else if (t === 'gravity_compress') {
    // NTFS LZX Gravitational Compression Core
    const bg = ctx.createRadialGradient(960, 160, 20, 960, 160, 420);
    bg.addColorStop(0, '#1e1145'); bg.addColorStop(1, '#070812');
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);

    const cx = 960, cy = 160;
    // Compression rings pulling inward
    for (let i = 0; i < 4; i++) {
      const r = ((1 - ((p + i * 0.25) % 1)) * 145) + 18;
      ctx.strokeStyle = `rgba(168, 85, 247, ${(r < 120 ? 0.55 : 0.2)})`;
      ctx.lineWidth = 1.8;
      ctx.beginPath(); ctx.arc(cx, cy, r, 0, TAU); ctx.stroke();
    }
    // Floating data blocks pulled into crystalline core
    for (const c of CUBES) {
      const u = (p * c.speed + c.ph / TAU) % 1;
      const dist = (1 - u) * c.dist + 22;
      const ang = c.ang + u * 2.2;
      const x = cx + Math.cos(ang) * dist;
      const y = cy + Math.sin(ang) * dist * 0.68;
      const sz = c.size * (1 - u * 0.55);
      ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
      ctx.fillStyle = `rgba(192, 132, 252, ${0.35 + u * 0.65})`;
      ctx.strokeStyle = '#e9d5ff'; ctx.lineWidth = 1;
      ctx.fillRect(-sz/2, -sz/2, sz, sz); ctx.strokeRect(-sz/2, -sz/2, sz, sz);
      ctx.restore();
    }
    // Dense diamond core
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(p * TAU);
    ctx.fillStyle = '#a855f7'; ctx.shadowColor = '#c084fc'; ctx.shadowBlur = 24;
    ctx.beginPath(); ctx.moveTo(0, -32); ctx.lineTo(32, 0); ctx.lineTo(0, 32); ctx.lineTo(-32, 0); ctx.closePath();
    ctx.fill(); ctx.shadowBlur = 0; ctx.restore();
    ctx.font = '800 13px "DejaVu Sans Mono", monospace'; ctx.textAlign = 'center'; ctx.fillStyle = '#ffffff';
    ctx.fillText('LZX', cx, cy + 5);

    drawTypography(p, '#a855f7', '#38bdf8');
  }

  else if (t === 'parallel_lanes') {
    // 8-Lane Parallel Fair-Share Data Highway
    ctx.fillStyle = '#060c18'; ctx.fillRect(0, 0, W, H);
    const lx = 700, lw = 460;
    for (let lane = 0; lane < 8; lane++) {
      const y = 42 + lane * 32;
      ctx.fillStyle = 'rgba(30, 41, 59, 0.7)';
      roundRect(ctx, lx, y, lw, 20, 6); ctx.fill();
      // Synced Fair-Share packet bursts racing in lockstep
      for (let b = 0; b < 3; b++) {
        const u = (p + b * 0.333 + (lane % 2) * 0.08) % 1;
        const bx = lx + u * (lw - 70);
        const g = ctx.createLinearGradient(bx, y, bx + 70, y);
        g.addColorStop(0, 'rgba(56, 189, 248, 0.0)');
        g.addColorStop(0.7, '#38bdf8');
        g.addColorStop(1, '#e0f2fe');
        ctx.fillStyle = g;
        roundRect(ctx, bx, y + 3, 70, 14, 4); ctx.fill();
      }
      ctx.font = '700 10px "DejaVu Sans Mono", monospace'; ctx.fillStyle = '#94a3b8';
      ctx.fillText(`CH-0${lane+1}`, lx - 44, y + 14);
    }
    drawTypography(p, '#38bdf8', '#818cf8');
  }

  else if (t === 'cyberpunk_hud') {
    // Cyberpunk 2077 Neon Yellow/Crimson Circular Replay Ring + Audio EQ
    ctx.fillStyle = '#0c080c'; ctx.fillRect(0, 0, W, H);
    // Diagonal cyber hazard stripes on right edge
    ctx.fillStyle = 'rgba(250, 204, 21, 0.07)';
    for (let i = -4; i < 20; i++) {
      ctx.beginPath();
      ctx.moveTo(740 + i * 28, 0); ctx.lineTo(754 + i * 28, 0);
      ctx.lineTo(680 + i * 28, H); ctx.lineTo(666 + i * 28, H);
      ctx.closePath(); ctx.fill();
    }
    const cx = 965, cy = 160;
    // Outer rotating circular replay buffer ring
    ctx.strokeStyle = 'rgba(250, 204, 21, 0.22)'; ctx.lineWidth = 10;
    ctx.beginPath(); ctx.arc(cx, cy, 98, 0, TAU); ctx.stroke();
    ctx.strokeStyle = '#facc15'; ctx.lineWidth = 10; ctx.shadowColor = '#facc15'; ctx.shadowBlur = 16;
    ctx.beginPath(); ctx.arc(cx, cy, 98, -Math.PI/2 + p * TAU, -Math.PI/2 + p * TAU + TAU * 0.72); ctx.stroke();
    ctx.shadowBlur = 0;

    // Pulsing REC dot + label
    const recOn = Math.sin(p * TAU * 2) > -0.2;
    if (recOn) {
      ctx.fillStyle = '#ef4444'; ctx.shadowColor = '#ef4444'; ctx.shadowBlur = 16;
      ctx.beginPath(); ctx.arc(cx - 34, cy - 22, 7, 0, TAU); ctx.fill(); ctx.shadowBlur = 0;
    }
    ctx.font = '800 18px "DejaVu Sans Mono", monospace'; ctx.fillStyle = '#fef08a'; ctx.textAlign = 'center';
    ctx.fillText('REC 60s', cx + 10, cy - 16);

    // Live WASAPI audio equalizer bars inside ring
    for (let i = 0; i < 11; i++) {
      const bh = 12 + Math.abs(Math.sin(p * TAU * 2 + i * 0.7)) * 38;
      ctx.fillStyle = i % 2 === 0 ? '#facc15' : '#f43f5e';
      ctx.fillRect(cx - 52 + i * 10, cy + 44 - bh, 6, bh);
    }
    drawTypography(p, '#facc15', '#f43f5e');
  }

  else if (t === 'kanji_ocr') {
    // Ink-black & Vermilion-Gold Japanese Kanji Field + Neural OCR Scanner Box
    const bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, '#0d090a'); bg.addColorStop(1, '#1a0f12');
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);

    // Grid of Japanese characters on the right
    ctx.font = '700 34px "Noto Sans CJK JP", "DejaVu Sans", sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const gx = 735, gy = 65;
    const scanIdx = Math.floor(p * 16) % 16;
    for (let i = 0; i < 16; i++) {
      const col = i % 4, row = Math.floor(i / 4);
      const x = gx + col * 105, y = gy + row * 64;
      const active = i === scanIdx;
      ctx.fillStyle = active ? '#ffffff' : 'rgba(248, 113, 113, 0.28)';
      if (active) { ctx.shadowColor = '#f43f5e'; ctx.shadowBlur = 18; }
      ctx.fillText(KANJI[i], x, y);
      ctx.shadowBlur = 0;
    }
    // Smoothly gliding OCR bounding box
    const smoothIdx = p * 16;
    const sc = Math.floor(smoothIdx) % 4, sr = Math.floor(smoothIdx / 4) % 4;
    const bx = gx + sc * 105 - 32, by = gy + sr * 64 - 28;
    ctx.strokeStyle = '#34d399'; ctx.lineWidth = 2.5;
    roundRect(ctx, bx, by, 64, 56, 8); ctx.stroke();
    // Popup furigana tag
    roundRect(ctx, bx - 10, by - 26, 84, 20, 5);
    ctx.fillStyle = '#065f46'; ctx.fill();
    ctx.font = '700 11px "DejaVu Sans Mono", monospace'; ctx.fillStyle = '#a7f3d0';
    ctx.fillText('OCR 99.4%', bx + 32, by - 16);

    drawTypography(p, '#f43f5e', '#fbbf24');
  }

  else if (t === 'dpi_shield') {
    // Emerald Matrix + DPI Firewall Barrier + 3-Segment SNI Packet Splitting Right Through It
    ctx.fillStyle = '#04120c'; ctx.fillRect(0, 0, W, H);
    const wallX = 955;
    // Vertical crimson DPI firewall wall
    const wg = ctx.createLinearGradient(wallX - 18, 0, wallX + 18, 0);
    wg.addColorStop(0, 'rgba(239,68,68,0)'); wg.addColorStop(0.5, 'rgba(239,68,68,0.55)'); wg.addColorStop(1, 'rgba(239,68,68,0)');
    ctx.fillStyle = wg; ctx.fillRect(wallX - 18, 28, 36, H - 56);
    ctx.strokeStyle = '#ef4444'; ctx.setLineDash([8, 6]); ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(wallX, 28); ctx.lineTo(wallX, H - 28); ctx.stroke();
    ctx.setLineDash([]);
    ctx.font = '700 11px "DejaVu Sans Mono", monospace'; ctx.fillStyle = '#fca5a5'; ctx.textAlign = 'center';
    ctx.fillText('DPI WALL', wallX, 20);

    // Packet approaches -> splits into 3 surgical glowing TLS 1.3 segments -> passes through cleanly
    const startX = 710, endX = 1150;
    const x = startX + p * (endX - startX);
    const splitAmt = Math.max(0, Math.min(1, (x - 810) / 80)) * Math.max(0, Math.min(1, (1090 - x) / 80));
    const offsets = [-46 * splitAmt, 0, 46 * splitAmt];
    offsets.forEach((dy, idx) => {
      const segW = splitAmt > 0.2 ? 42 : 76;
      const sy = 160 + dy - 12;
      roundRect(ctx, x - segW/2 + (idx - 1) * 14 * splitAmt, sy, segW, 24, 6);
      ctx.fillStyle = '#10b981'; ctx.shadowColor = '#34d399'; ctx.shadowBlur = 14;
      ctx.fill(); ctx.shadowBlur = 0;
      ctx.fillStyle = '#022c22'; ctx.font = '800 10px "DejaVu Sans Mono", monospace';
      ctx.fillText(splitAmt > 0.2 ? `S${idx+1}` : 'TLS 1.3', x + (idx - 1) * 14 * splitAmt, sy + 15);
    });
    drawTypography(p, '#10b981', '#6ee7b7');
  }

  else if (t === 'blueprint_scope') {
    // Engineering Cyan Blueprint Grid + Dual-Channel Live Oscilloscope
    ctx.fillStyle = '#061322'; ctx.fillRect(0, 0, W, H);
    ctx.strokeStyle = 'rgba(56, 189, 248, 0.12)'; ctx.lineWidth = 1;
    for (let x = 0; x < W; x += 28) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
    for (let y = 0; y < H; y += 28) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }

    // Oscilloscope viewport on right
    roundRect(ctx, 710, 46, 445, 228, 14);
    ctx.fillStyle = 'rgba(2, 12, 24, 0.85)'; ctx.fill();
    ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 1.8; ctx.stroke();

    // Channel 1 sine wave
    ctx.beginPath();
    for (let i = 0; i <= 420; i += 4) {
      const x = 722 + i;
      const y = 130 + Math.sin(i * 0.035 - p * TAU * 2) * 34;
      if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.6; ctx.shadowColor = '#38bdf8'; ctx.shadowBlur = 10; ctx.stroke(); ctx.shadowBlur = 0;

    // Channel 2 square/pulse wave
    ctx.beginPath();
    for (let i = 0; i <= 420; i += 4) {
      const x = 722 + i;
      const s = Math.sin(i * 0.025 + p * TAU) > 0 ? -1 : 1;
      const y = 215 + s * 22;
      if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.strokeStyle = '#a78bfa'; ctx.lineWidth = 2.2; ctx.stroke();

    drawTypography(p, '#38bdf8', '#a78bfa');
  }

  else if (t === 'anime_stream') {
    // Sakura-Pink & Sky-Blue Anime Diagonal Speedlines + Floating AniList Score Cards
    const bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, '#0c0a1d'); bg.addColorStop(1, '#220e28');
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);

    // Animated diagonal speedlines
    for (let i = 0; i < 16; i++) {
      const u = (p + i * 0.0625) % 1;
      const x = 680 + u * 620;
      ctx.strokeStyle = i % 2 === 0 ? 'rgba(244, 114, 182, 0.35)' : 'rgba(56, 189, 248, 0.35)';
      ctx.lineWidth = 2 + (i % 3);
      ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x - 140, H); ctx.stroke();
    }
    // Floating AniList Score Cards
    const scores = [['★ 9.1', 'WATCHING', '#38bdf8'], ['★ 8.7', 'PLANNING', '#f472b6'], ['★ 9.4', 'COMPLETED', '#34d399']];
    scores.forEach((sc, i) => {
      const bx = 740 + i * 145;
      const by = 92 + Math.sin(p * TAU + i * 2.1) * 18 + (i % 2) * 38;
      roundRect(ctx, bx, by, 128, 72, 12);
      ctx.fillStyle = 'rgba(15, 23, 42, 0.85)'; ctx.fill();
      ctx.strokeStyle = sc[2]; ctx.lineWidth = 1.8; ctx.stroke();
      ctx.font = '800 20px "DejaVu Sans", sans-serif'; ctx.fillStyle = '#fde047';
      ctx.fillText(sc[0], bx + 16, by + 34);
      ctx.font = '700 11px "DejaVu Sans Mono", monospace'; ctx.fillStyle = sc[2];
      ctx.fillText(sc[1], bx + 16, by + 56);
    });
    drawTypography(p, '#f472b6', '#38bdf8');
  }

  else if (t === 'retro_filmstrip') {
    // Python Blue/Gold Scrolling Filmstrip Sprockets + Retro Terminal Trace
    ctx.fillStyle = '#090d16'; ctx.fillRect(0, 0, W, H);
    const fx = 700, fy = 68, fw = 460, fh = 184;
    ctx.fillStyle = '#111827'; roundRect(ctx, fx, fy, fw, fh, 10); ctx.fill();
    ctx.strokeStyle = '#3b82f6'; ctx.lineWidth = 2; ctx.stroke();

    // Scrolling filmstrip frames
    ctx.save();
    ctx.beginPath(); ctx.rect(fx + 6, fy + 6, fw - 12, fh - 12); ctx.clip();
    const shift = p * 110;
    for (let i = -1; i < 6; i++) {
      const rx = fx + i * 110 - shift;
      // Sprocket holes top & bottom
      ctx.fillStyle = '#facc15';
      for (let s = 0; s < 4; s++) {
        ctx.fillRect(rx + 8 + s * 26, fy + 10, 12, 10);
        ctx.fillRect(rx + 8 + s * 26, fy + fh - 20, 12, 10);
      }
      roundRect(ctx, rx + 6, fy + 30, 98, 124, 6);
      ctx.fillStyle = 'rgba(30, 58, 138, 0.45)'; ctx.fill();
      ctx.strokeStyle = 'rgba(96, 165, 250, 0.55)'; ctx.lineWidth = 1.2; ctx.stroke();
      ctx.font = '700 12px "DejaVu Sans Mono", monospace'; ctx.fillStyle = '#93c5fd';
      ctx.fillText(`FRM #${100 + ((i + 10) % 6)}`, rx + 18, fy + 96);
    }
    ctx.restore();
    drawTypography(p, '#3b82f6', '#facc15');
  }
};

window.renderFrame(0);
})();
</script>
</body>
</html>
"""

async def render_all(out_dir, only_ids=None):
    os.makedirs(out_dir, exist_ok=True)
    port = 9229
    user_data = tempfile.mkdtemp(prefix="mbs_chrome_")
    chrome = subprocess.Popen(
        [
            "chromium",
            "--headless=new",
            "--no-sandbox",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            f"--remote-debugging-port={port}",
            f"--user-data-dir={user_data}",
            f"--window-size={WIDTH},{HEIGHT}",
            "about:blank",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        ws_url = None
        for _ in range(50):
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=1) as r:
                    tabs = json.loads(r.read().decode())
                    for t in tabs:
                        if t.get("type") == "page" and "webSocketDebuggerUrl" in t:
                            ws_url = t["webSocketDebuggerUrl"]
                            break
                if ws_url:
                    break
            except Exception:
                time.sleep(0.15)
        if not ws_url:
            raise RuntimeError("Failed to connect to headless Chromium CDP")

        async with websockets.connect(ws_url, max_size=20 * 1024 * 1024) as ws:
            msg_id = 0
            async def cdp(method, params=None):
                nonlocal msg_id
                msg_id += 1
                await ws.send(json.dumps({"id": msg_id, "method": method, "params": params or {}}))
                while True:
                    resp = json.loads(await ws.recv())
                    if resp.get("id") == msg_id:
                        if "error" in resp:
                            raise RuntimeError(f"CDP {method} error: {resp['error']}")
                        return resp.get("result", {})

            await cdp("Emulation.setDeviceMetricsOverride", {
                "width": WIDTH, "height": HEIGHT, "deviceScaleFactor": 1, "mobile": False
            })

            for scene in SCENES:
                if only_ids and scene["id"] not in only_ids:
                    continue
                t0 = time.time()
                html = HTML_TEMPLATE.replace("__CONFIG_JSON__", json.dumps(scene))
                await cdp("Page.navigate", {"url": "about:blank"})
                await asyncio.sleep(0.05)
                ft = await cdp("Page.getFrameTree")
                frame_id = ft["frameTree"]["frame"]["id"]
                await cdp("Page.setDocumentContent", {"frameId": frame_id, "html": html})
                await asyncio.sleep(0.15)

                fdir = os.path.join(out_dir, f"frames_{scene['id']}")
                os.makedirs(fdir, exist_ok=True)
                for fi in range(TOTAL_FRAMES):
                    prog = fi / TOTAL_FRAMES
                    await cdp("Runtime.evaluate", {"expression": f"window.renderFrame({prog:.6f})"})
                    shot = await cdp("Page.captureScreenshot", {"format": "png"})
                    with open(os.path.join(fdir, f"f_{fi:03d}.png"), "wb") as fp:
                        fp.write(base64.b64decode(shot["data"]))

                webp_path = os.path.join(out_dir, f"{scene['id']}.webp")
                subprocess.run([
                    "ffmpeg", "-y", "-framerate", str(FPS),
                    "-i", os.path.join(fdir, "f_%03d.png"),
                    "-vcodec", "libwebp_anim", "-loop", "0",
                    "-lossless", "0", "-quality", "75", "-compression_level", "5",
                    "-pix_fmt", "yuva420p", webp_path
                ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

                # Keep frame 15 as preview PNG for visual QA inspection
                shutil.copy(os.path.join(fdir, "f_015.png"), os.path.join(out_dir, f"preview_{scene['id']}.png"))
                shutil.rmtree(fdir, ignore_errors=True)
                sz_kb = os.path.getsize(webp_path) / 1024
                print(f"[OK] {scene['id']:16s} ({scene['theme']:18s}) -> {sz_kb:6.1f} KB in {time.time()-t0:.1f}s")
    finally:
        chrome.terminate()
        try:
            chrome.wait(timeout=3)
        except Exception:
            chrome.kill()
        shutil.rmtree(user_data, ignore_errors=True)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/working_dir/c_c132387b0c1e4df7/artifacts/file_generation/ttl=63d/intermediate/banners"
    only = set(sys.argv[2:]) if len(sys.argv) > 2 else None
    asyncio.run(render_all(out, only))
