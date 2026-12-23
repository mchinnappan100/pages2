#!/usr/bin/env python3
"""Generate 9:16 and 16:9 scene card PNGs for the Docker Mastery lecture."""

import os, textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import matplotlib.patheffects as pe
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_916  = os.path.join(BASE, 'docker_scene_cards')
OUT_169  = os.path.join(BASE, 'docker_scene_cards_16x9')
os.makedirs(OUT_916, exist_ok=True)
os.makedirs(OUT_169, exist_ok=True)

# ── Palette ───────────────────────────────────────────────────────────────────
BG     = '#0a0e1a'
PANEL  = '#0f1525'
CARD   = '#141d35'
BORDER = '#1e2d50'
WHITE  = '#e8f0ff'
DIM    = '#6a7fa8'
MUTED  = '#2a3550'

# Docker brand blue + accent cycle
ACCENT_CYCLE = [
    '#2496ed',  # Docker blue         — Hook
    '#e53e3e',  # red                 — The Problem
    '#38b2ac',  # teal                — What is a Container
    '#805ad5',  # purple              — Architecture
    '#d69e2e',  # amber               — Images & Layers
    '#38a169',  # green               — Dockerfile
    '#2496ed',  # Docker blue         — Commands
    '#e67e22',  # orange              — Volumes
    '#3182ce',  # blue                — Networking
    '#00b5d8',  # cyan                — Compose
    '#9f7aea',  # violet              — Registries
    '#f56565',  # coral               — Best Practices
    '#48bb78',  # mint                — Call to Action
]

# ── Scene definitions ─────────────────────────────────────────────────────────
SCENES = [
    {
        'slug': '00_hook',
        'num': '',
        'label': 'MASTERING DOCKER',
        'title': 'Build, Ship & Run Anywhere',
        'bullets': [
            'From zero to production-ready',
            'Containers, Images, Volumes',
            'Networking & Docker Compose',
            'No prior experience needed',
        ],
        'icon': '🐳',
        'icon_txt': '[ docker run hello-world ]',
    },
    {
        'slug': '01_problem',
        'num': 'S1',
        'label': 'The Problem',
        'title': '"Works on My Machine"',
        'bullets': [
            'Different OS & library versions',
            'Environment config drift',
            'Reproducibility nightmare',
            'Docker: one portable unit',
        ],
        'icon_txt': '[ DEPENDENCY HELL ]',
    },
    {
        'slug': '02_container',
        'num': 'S2',
        'label': 'What is a Container?',
        'title': 'Lightweight Isolated Process',
        'bullets': [
            'Shares the host OS kernel',
            'No full OS — just what you need',
            'Starts in milliseconds',
            'Runs the same everywhere',
        ],
        'icon_txt': '[ Container ≠ VM ]',
    },
    {
        'slug': '03_architecture',
        'num': 'S3',
        'label': 'Docker Architecture',
        'title': 'Client · Daemon · Registry',
        'bullets': [
            'Docker CLI → sends commands',
            'Docker Daemon → does the work',
            'Images → read-only templates',
            'Registry → stores & distributes',
        ],
        'icon_txt': '[ CLIENT — SERVER ]',
    },
    {
        'slug': '04_images',
        'num': 'S4',
        'label': 'Images & Layers',
        'title': 'Read-Only Layered Templates',
        'bullets': [
            'Each Dockerfile step = one layer',
            'Layers are cached automatically',
            'Only changed layers rebuild',
            'Efficient: think "git for files"',
        ],
        'icon_txt': '[ LAYER CACHE ]',
    },
    {
        'slug': '05_dockerfile',
        'num': 'S5',
        'label': 'Your First Dockerfile',
        'title': 'A Recipe for Your Image',
        'bullets': [
            'FROM  — base image',
            'RUN   — shell commands',
            'COPY  — files into image',
            'CMD   — default startup command',
        ],
        'icon_txt': '[ Dockerfile ]',
    },
    {
        'slug': '06_commands',
        'num': 'S6',
        'label': 'Essential Commands',
        'title': 'Your Daily Docker Toolkit',
        'bullets': [
            'docker build -t myapp .',
            'docker run -p 8080:80 myapp',
            'docker ps  |  docker logs',
            'docker stop  |  docker rm',
        ],
        'icon_txt': '[ CLI TOOLKIT ]',
    },
    {
        'slug': '07_volumes',
        'num': 'S7',
        'label': 'Volumes',
        'title': 'Persistent Data Beyond the Container',
        'bullets': [
            'Containers are ephemeral',
            'Named volumes → databases',
            'Bind mounts → dev hot-reload',
            'docker run -v data:/app/data',
        ],
        'icon_txt': '[ PERSIST DATA ]',
    },
    {
        'slug': '08_networking',
        'num': 'S8',
        'label': 'Networking',
        'title': 'Containers Talking to Each Other',
        'bullets': [
            'Default bridge network',
            'Reach peers by container name',
            'docker run -p 8080:80  →  publish',
            'Compose auto-creates network',
        ],
        'icon_txt': '[ -p HOST:CONTAINER ]',
    },
    {
        'slug': '09_compose',
        'num': 'S9',
        'label': 'Docker Compose',
        'title': 'Multi-Container Apps in One File',
        'bullets': [
            'docker-compose.yml  declares all services',
            'docker compose up  →  start everything',
            'docker compose down  →  clean up',
            'Services find each other by name',
        ],
        'icon_txt': '[ compose up ]',
    },
    {
        'slug': '10_registry',
        'num': 'S10',
        'label': 'Registries',
        'title': 'Docker Hub & Private Registries',
        'bullets': [
            'Docker Hub: public images',
            'docker push / docker pull',
            'AWS ECR · GCP AR · Azure ACR',
            'Tag images for version rollback',
        ],
        'icon_txt': '[ docker push ]',
    },
    {
        'slug': '11_bestpractices',
        'num': 'S11',
        'label': 'Best Practices',
        'title': 'Production-Ready Docker',
        'bullets': [
            'Never run as root — add a user',
            'Multi-stage builds → small images',
            'No secrets baked into images',
            'Set CPU & memory limits',
        ],
        'icon_txt': '[ PROD READY ]',
    },
    {
        'slug': '12_cta',
        'num': '',
        'label': 'KEEP PRACTISING',
        'title': 'You\'ve Got the Foundation',
        'bullets': [
            'Containerise one project today',
            'Push it to Docker Hub',
            'Add Docker Compose next',
            'The best way to learn: use it',
        ],
        'icon_txt': '[ docker compose up ]',
    },
]

# ── Helpers ───────────────────────────────────────────────────────────────────
def stars(ax, n=200, seed=0):
    rng = np.random.default_rng(seed)
    for x, y, s, a in zip(rng.uniform(0, 1, n), rng.uniform(0, 1, n),
                           rng.uniform(.3, 1.8, n), rng.uniform(.1, .6, n)):
        ax.plot(x, y, 'o', color=WHITE, ms=s, alpha=a,
                transform=ax.transAxes, clip_on=False)

def glow(ax, x, y, txt, col, size, weight='bold', ha='center', va='center'):
    t = ax.text(x, y, txt, ha=ha, va=va, fontsize=size,
                fontweight=weight, color=col, zorder=5)
    t.set_path_effects([pe.withStroke(linewidth=size * .2, foreground=col + '44'),
                        pe.Normal()])
    return t

def pill(ax, cx, cy, label, col, fsize=11):
    ax.text(cx, cy, label, ha='center', va='center', fontsize=fsize,
            fontweight='bold', color=BG,
            bbox=dict(boxstyle='round,pad=0.35', facecolor=col,
                      edgecolor='none'), zorder=6)

def card_bg(ax, x, y, w, h, col, border):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
        boxstyle='round,pad=0,rounding_size=0.025',
        facecolor=col, edgecolor=border, linewidth=1.5,
        transform=ax.transData, clip_on=False, zorder=2))

def wrap(text, width=28):
    return textwrap.wrap(text, width=width)

# ── 9:16 card ─────────────────────────────────────────────────────────────────
def render_916(scene, idx):
    W, H = 10.8, 19.2
    fig = plt.figure(figsize=(W, H), facecolor=BG)
    ax  = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')

    accent = ACCENT_CYCLE[idx % len(ACCENT_CYCLE)]
    stars(ax, seed=idx)

    # top gradient stripe
    for k, a in enumerate(np.linspace(0, .28, 55)):
        ax.axhspan(H - k * .085, H - (k - 1) * .085,
                   facecolor=accent, alpha=a, zorder=0)

    # Docker whale icon (simple shapes)
    _whale(ax, W / 2, H - 0.55, accent)

    # badge & label
    if scene['num']:
        pill(ax, W / 2, H - 1.5, f"  {scene['num']}  ", accent, fsize=18)
    ax.text(W / 2, H - 2.1, scene['label'],
            ha='center', va='center', fontsize=13, fontweight='bold',
            color=accent, zorder=5)

    # divider
    ax.plot([1.0, W - 1.0], [H - 2.5, H - 2.5], color=BORDER, lw=1.2, zorder=3)
    ax.plot([3.5, W - 3.5], [H - 2.52, H - 2.52], color=accent, lw=0.6, alpha=0.5)

    # title
    ty = H - 3.6
    for line in wrap(scene['title'], width=22):
        glow(ax, W / 2, ty, line, WHITE, 24, weight='black')
        ty -= 1.1

    # icon tag
    ax.text(W / 2, ty - 0.45, scene['icon_txt'],
            ha='center', va='center', fontsize=11, color=accent, fontweight='bold',
            fontfamily='DejaVu Sans Mono',
            bbox=dict(boxstyle='round,pad=0.3', facecolor=accent + '18',
                      edgecolor=accent + '44'), zorder=5)

    # bullet card
    ct, cb = H * 0.30, H * 0.08
    card_bg(ax, 0.7, cb, W - 1.4, ct - cb, CARD, accent + '33')

    by = ct - 0.55
    for bullet in scene['bullets']:
        ax.plot(1.3, by + 0.07, 'o', color=accent, ms=5, zorder=5)
        blines = wrap(bullet, width=30)
        for j, bl in enumerate(blines):
            ax.text(1.65, by - j * 0.52, bl,
                    ha='left', va='center', fontsize=14,
                    color=WHITE if j == 0 else DIM, zorder=5)
        by -= 0.55 + (len(blines) - 1) * 0.52 + 0.35

    # progress dots
    total = len(SCENES)
    sp = (W - 2.0) / (total - 1)
    for k in range(total):
        ax.plot(1.0 + k * sp, cb - 0.5, 'o',
                color=accent if k == idx else MUTED,
                ms=5 if k == idx else 3, zorder=5)

    ax.text(W / 2, 0.42, 'Mastering Docker  ·  Complete Lecture Series',
            ha='center', va='center', fontsize=10, color=DIM, zorder=5)

    path = os.path.join(OUT_916, f"{scene['slug']}.png")
    fig.savefig(path, dpi=100, bbox_inches='tight', facecolor=BG)
    plt.close(fig)
    print(f'  9:16  {scene["slug"]}.png')

# ── 16:9 card ─────────────────────────────────────────────────────────────────
def render_169(scene, idx):
    W, H = 19.2, 10.8
    fig = plt.figure(figsize=(W, H), facecolor=BG)
    ax  = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis('off')

    accent = ACCENT_CYCLE[idx % len(ACCENT_CYCLE)]
    stars(ax, n=280, seed=idx + 50)

    LEFT = 7.2
    for k, a in enumerate(np.linspace(0, .30, 60)):
        ax.axvspan(k * .12, (k + 1) * .12, facecolor=accent, alpha=a, zorder=0)
    ax.plot([LEFT, LEFT], [0.4, H - 0.4], color=BORDER, lw=1.5, zorder=3)
    ax.plot([LEFT, LEFT], [H * .2, H * .8], color=accent, lw=1.0, alpha=0.5)

    lcx = LEFT / 2.0
    _whale(ax, lcx, H - 0.6, accent)

    if scene['num']:
        pill(ax, lcx, H - 1.4, f"  {scene['num']}  ", accent, fsize=20)
    ax.text(lcx, H - 2.3, scene['label'],
            ha='center', va='center', fontsize=13, fontweight='bold',
            color=accent, zorder=5)
    ax.plot([0.6, LEFT - 0.4], [H - 2.75, H - 2.75], color=BORDER, lw=1.0)

    ty = H - 3.7
    for line in wrap(scene['title'], width=20):
        glow(ax, lcx, ty, line, WHITE, 26, weight='black')
        ty -= 1.2

    ax.text(lcx, ty - 0.5, scene['icon_txt'],
            ha='center', va='center', fontsize=11, color=accent, fontweight='bold',
            fontfamily='DejaVu Sans Mono',
            bbox=dict(boxstyle='round,pad=0.3', facecolor=accent + '18',
                      edgecolor=accent + '44'), zorder=5)

    total = len(SCENES)
    dw = (LEFT - 1.2) / (total - 1)
    for k in range(total):
        ax.plot(0.6 + k * dw, 0.6, 'o',
                color=accent if k == idx else MUTED,
                ms=5 if k == idx else 3, zorder=5)

    rx0, rx1 = LEFT + 0.6, W - 0.6
    card_bg(ax, rx0, 0.6, rx1 - rx0, H - 1.2, CARD, accent + '33')

    by = H - 1.4
    for bullet in scene['bullets']:
        ax.plot(rx0 + 0.5, by + 0.06, 'o', color=accent, ms=6, zorder=5)
        blines = wrap(bullet, width=42)
        for j, bl in enumerate(blines):
            ax.text(rx0 + 0.9, by - j * 0.5, bl,
                    ha='left', va='center', fontsize=16,
                    color=WHITE if j == 0 else DIM, zorder=5)
        by -= 0.55 + (len(blines) - 1) * 0.5 + 0.65

    ax.text(W / 2, 0.28, 'Mastering Docker  ·  Complete Lecture Series',
            ha='center', va='center', fontsize=10, color=DIM, zorder=5)

    path = os.path.join(OUT_169, f"{scene['slug']}_16x9.png")
    fig.savefig(path, dpi=100, bbox_inches='tight', facecolor=BG)
    plt.close(fig)
    print(f'  16:9  {scene["slug"]}_16x9.png')

# ── Docker whale deco (minimal SVG-style drawn with patches) ─────────────────
def _whale(ax, cx, cy, col):
    # Simple whale silhouette using ellipses and wedge
    body = mpatches.Ellipse((cx, cy), 1.0, 0.45,
                             facecolor=col, alpha=0.25, zorder=4)
    ax.add_patch(body)
    # spout
    ax.plot([cx + 0.15, cx + 0.15], [cy + 0.22, cy + 0.44],
            color=col, lw=2, alpha=0.4, zorder=4)
    # eye dot
    ax.plot(cx - 0.18, cy + 0.04, 'o', color=col, ms=3, alpha=0.6, zorder=5)

# ── Main ──────────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print(f'Generating {len(SCENES)} × 9:16 Docker scene cards → {OUT_916}')
    for i, scene in enumerate(SCENES):
        render_916(scene, i)

    print(f'\nGenerating {len(SCENES)} × 16:9 Docker scene cards → {OUT_169}')
    for i, scene in enumerate(SCENES):
        render_169(scene, i)

    print(f'\nDone. {len(SCENES) * 2} PNGs written total.')
