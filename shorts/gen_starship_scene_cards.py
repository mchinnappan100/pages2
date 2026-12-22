#!/usr/bin/env python3
"""Generate one 1080x1920 (9:16) infographic card per scene for Starship Flight 16 Q&A."""

import os, math, textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import matplotlib.patheffects as pe
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'starship_scene_cards')
os.makedirs(OUT, exist_ok=True)

# ── Palette ──────────────────────────────────────────────────────────────────
BG     = '#05050f'
PANEL  = '#0d0d1f'
CARD   = '#141428'
BORDER = '#1e1e3f'
WHITE  = '#f0f4ff'
DIM    = '#8898bb'
MUTED  = '#3a4060'

ACCENT_CYCLE = ['#22d3ee','#f5c842','#10b981','#f97316','#a78bfa','#f43f5e',
                '#38bdf8','#34d399','#fb923c','#c084fc','#22d3ee','#f5c842']

def stars(ax, n=220, seed=0):
    rng = np.random.default_rng(seed)
    for x, y, s, a in zip(rng.uniform(0,1,n), rng.uniform(0,1,n),
                           rng.uniform(.3,2.2,n), rng.uniform(.15,.8,n)):
        ax.plot(x, y, 'o', color=WHITE, ms=s, alpha=a,
                transform=ax.transAxes, clip_on=False)

def glow(ax, x, y, txt, col, size, weight='bold', ha='center', va='center'):
    t = ax.text(x, y, txt, ha=ha, va=va, fontsize=size,
                fontweight=weight, color=col, zorder=5)
    t.set_path_effects([pe.withStroke(linewidth=size*.22, foreground=col+'44'),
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

def wrap_lines(text, width=28):
    return textwrap.wrap(text, width=width)

# ── Scene definitions ─────────────────────────────────────────────────────────
SCENES = [
    {
        'slug': '00_hook',
        'num': '',
        'label': 'STARSHIP  FLIGHT 16',
        'title': 'SpaceX Just Made History Again',
        'bullets': [
            'December 21, 2026 — Starbase, Texas',
            'Super Heavy booster caught at launch tower',
            'First half of a double-catch attempt',
            'Ship 43 return scheduled next',
        ],
        'icon': '🚀',
        'icon_txt': '[LAUNCH]',
    },
    {
        'slug': '01_q1',
        'num': 'Q1',
        'label': 'What Happened?',
        'title': 'Starship Flight 16 — Key Events',
        'bullets': [
            'Version 3 Super Heavy launched Dec 21',
            'Booster returned & caught at Starbase tower',
            'Mechazilla chopstick arms grabbed the booster',
            'Ship 43 mission continued after separation',
        ],
        'icon_txt': '[ DEC 21 · 2026 ]',
    },
    {
        'slug': '02_q2',
        'num': 'Q2',
        'label': 'What is a Double Catch?',
        'title': 'Catching Both Halves of Starship',
        'bullets': [
            'Booster caught at tower on the way down',
            'Ship also caught at tower on return',
            'No landing legs or ocean splashdown',
            'Full reuse from the same launch stand',
        ],
        'icon_txt': '[ BOOSTER + SHIP ]',
    },
    {
        'slug': '03_q3',
        'num': 'Q3',
        'label': 'Version 3 Super Heavy',
        'title': 'The World\'s Most Powerful Booster',
        'bullets': [
            'Upgraded reliability & performance vs V1/V2',
            '33 Raptor engines generating ~16.7M lbf thrust',
            'Designed for rapid reuse — no landing legs',
            'Caught by tower, refueled, and relaunched',
        ],
        'icon_txt': '[ 33 RAPTORS ]',
    },
    {
        'slug': '04_q4',
        'num': 'Q4',
        'label': 'How Mechazilla Works',
        'title': 'The Chopstick Catch System',
        'bullets': [
            'Two giant hydraulic arms on the launch tower',
            'Booster fires engines to null its velocity',
            'Arms close around the grid fin mounts',
            'Vehicle grabbed out of the air mid-descent',
        ],
        'icon_txt': '[ CHOPSTICKS ]',
    },
    {
        'slug': '05_q5',
        'num': 'Q5',
        'label': 'What is Ship 43?',
        'title': 'The Starship Upper Stage',
        'bullets': [
            'Second stage — carries payload or crew',
            'Reaches orbital / suborbital velocities',
            'Planned tower catch on return to Starbase',
            'First upper stage tower recovery attempt',
        ],
        'icon_txt': '[ UPPER STAGE ]',
    },
    {
        'slug': '06_q6',
        'num': 'Q6',
        'label': 'Why Reusability Matters',
        'title': 'Rewriting the Economics of Space',
        'bullets': [
            'Expendable rockets: cost per kg very high',
            'Reusable Starship: target ~$100/kg to orbit',
            'Enables hundreds of flights per year',
            'The only path to a city on Mars',
        ],
        'icon_txt': '[ $100 / KG TARGET ]',
    },
    {
        'slug': '07_q7',
        'num': 'Q7',
        'label': 'Starbase, Texas',
        'title': 'SpaceX\'s Dedicated Starship Facility',
        'bullets': [
            'Located near Boca Chica, South Texas',
            'Built from scratch for Starship development',
            'Manufacturing + testing + launch on-site',
            'Second site under development in Florida',
        ],
        'icon_txt': '[ BOCA CHICA · TX ]',
    },
    {
        'slug': '08_q8',
        'num': 'Q8',
        'label': 'Booster Catch History',
        'title': 'From Experiment to Routine',
        'bullets': [
            'First booster catch: Flight 5, Oct 2024',
            'Each flight refined the catch procedure',
            'By Flight 16, catches are expected',
            'Rapid iteration is the SpaceX method',
        ],
        'icon_txt': '[ FLIGHT 5 → 16 ]',
    },
    {
        'slug': '09_q9',
        'num': 'Q9',
        'label': 'Starship\'s Mission',
        'title': 'From Earth Orbit to Mars',
        'bullets': [
            'Deploy large Starlink satellite batches',
            'NASA Artemis Human Landing System (Moon)',
            'Commercial cargo and crewed flights',
            'Ultimately: Mars colonization',
        ],
        'icon_txt': '[ MOON · MARS ]',
    },
    {
        'slug': '10_q10',
        'num': 'Q10',
        'label': 'What a Full Double Catch Means',
        'title': 'Full End-to-End Recovery',
        'bullets': [
            'Both booster and Ship recovered in one flight',
            'Validates the entire reusability architecture',
            'Focus shifts to reducing turnaround time',
            'More flights per year → costs keep falling',
        ],
        'icon_txt': '[ HISTORY MADE ]',
    },
    {
        'slug': '11_cta',
        'num': '',
        'label': 'FOLLOW  FOR  MORE',
        'title': 'SpaceX is Rewriting Spaceflight',
        'bullets': [
            'Subscribe for daily space breakdowns',
            'Drop a rocket if you watched it live',
            'Share with a fellow space fan',
            'The future is becoming multi-planetary',
        ],
        'icon_txt': '[ SUBSCRIBE ]',
    },
]

# ── Render one card ──────────────────────────────────────────────────────────
def render_scene(scene, idx):
    W_in, H_in = 10.8, 19.2          # 1080×1920 at 100 dpi
    fig = plt.figure(figsize=(W_in, H_in), facecolor=BG)
    ax  = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W_in); ax.set_ylim(0, H_in)
    ax.axis('off'); ax.set_facecolor(BG)

    accent = ACCENT_CYCLE[idx % len(ACCENT_CYCLE)]
    stars(ax, seed=idx)

    # ── top accent stripe ────────────────────────────────────────────────────
    for k, a in enumerate(np.linspace(0, .25, 50)):
        ax.axhspan(H_in - k*.085, H_in - (k-1)*.085,
                   facecolor=accent, alpha=a, zorder=0)

    # ── scene number badge ───────────────────────────────────────────────────
    if scene['num']:
        pill(ax, W_in/2, H_in - 1.1, f"  {scene['num']}  ", accent, fsize=18)

    # ── label (Flight 16 / Q-label) ──────────────────────────────────────────
    ax.text(W_in/2, H_in - 1.9, scene['label'],
            ha='center', va='center', fontsize=13, fontweight='bold',
            color=accent, zorder=5)

    # ── divider ──────────────────────────────────────────────────────────────
    ax.plot([1.0, W_in-1.0], [H_in-2.3, H_in-2.3],
            color=BORDER, lw=1.2, zorder=3)
    ax.plot([3.5, W_in-3.5], [H_in-2.32, H_in-2.32],
            color=accent, lw=0.6, alpha=0.5, zorder=3)

    # ── title ────────────────────────────────────────────────────────────────
    title_lines = wrap_lines(scene['title'], width=22)
    ty = H_in - 3.4
    for line in title_lines:
        glow(ax, W_in/2, ty, line, WHITE, 24, weight='black')
        ty -= 1.1

    # ── icon text tag ────────────────────────────────────────────────────────
    ax.text(W_in/2, ty - 0.4, scene['icon_txt'],
            ha='center', va='center', fontsize=11,
            color=accent, fontweight='bold',
            fontfamily='DejaVu Sans Mono',
            bbox=dict(boxstyle='round,pad=0.3', facecolor=accent+'18',
                      edgecolor=accent+'44'), zorder=5)

    # ── bullets ──────────────────────────────────────────────────────────────
    card_top    = H_in * 0.3
    card_bottom = H_in * 0.08
    card_bg(ax, 0.7, card_bottom, W_in - 1.4, card_top - card_bottom,
            CARD, accent + '33')

    by = card_top - 0.55
    for bullet in scene['bullets']:
        # dot
        ax.plot(1.3, by + 0.07, 'o', color=accent, ms=5, zorder=5)
        # text — wrap long bullets
        blines = wrap_lines(bullet, width=30)
        for j, bline in enumerate(blines):
            ax.text(1.65, by - j * 0.52, bline,
                    ha='left', va='center', fontsize=14,
                    color=WHITE if j == 0 else DIM, zorder=5)
        by -= 0.55 + (len(blines) - 1) * 0.52 + 0.35

    # ── progress dots ────────────────────────────────────────────────────────
    total = len(SCENES)
    dot_spacing = (W_in - 2.0) / (total - 1)
    for k in range(total):
        col = accent if k == idx else MUTED
        ax.plot(1.0 + k * dot_spacing, card_bottom - 0.5, 'o',
                color=col, ms=5 if k == idx else 3, zorder=5)

    # ── bottom branding ──────────────────────────────────────────────────────
    ax.text(W_in/2, 0.45, 'SpaceX Starship  ·  Flight 16  ·  Dec 2026',
            ha='center', va='center', fontsize=10, color=MUTED, zorder=5)

    fname = f"{scene['slug']}.png"
    path  = os.path.join(OUT, fname)
    fig.savefig(path, dpi=100, bbox_inches='tight', facecolor=BG)
    plt.close(fig)
    print(f'  {fname}')
    return fname

# ── Render 16:9 landscape card ───────────────────────────────────────────────
OUT_16x9 = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         'starship_scene_cards_16x9')
os.makedirs(OUT_16x9, exist_ok=True)

def render_scene_16x9(scene, idx):
    W_in, H_in = 19.2, 10.8          # 1920×1080 at 100 dpi
    fig = plt.figure(figsize=(W_in, H_in), facecolor=BG)
    ax  = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W_in); ax.set_ylim(0, H_in)
    ax.axis('off'); ax.set_facecolor(BG)

    accent = ACCENT_CYCLE[idx % len(ACCENT_CYCLE)]
    stars(ax, n=300, seed=idx + 50)

    # ── left accent column ──────────────────────────────────────────────────
    LEFT = 7.2   # divider x position
    for k, a in enumerate(np.linspace(0, .30, 60)):
        ax.axvspan(k * .12, (k + 1) * .12, facecolor=accent, alpha=a, zorder=0)

    # Vertical divider
    ax.plot([LEFT, LEFT], [0.4, H_in - 0.4], color=BORDER, lw=1.5, zorder=3)
    ax.plot([LEFT, LEFT], [H_in * .2, H_in * .8],
            color=accent, lw=1.0, alpha=0.5, zorder=3)

    # ── left panel — badge, label, title, icon ──────────────────────────────
    left_cx = LEFT / 2.0

    if scene['num']:
        pill(ax, left_cx, H_in - 1.2, f"  {scene['num']}  ", accent, fsize=20)

    ax.text(left_cx, H_in - 2.2, scene['label'],
            ha='center', va='center', fontsize=13, fontweight='bold',
            color=accent, zorder=5)

    ax.plot([0.6, LEFT - 0.4], [H_in - 2.65, H_in - 2.65],
            color=BORDER, lw=1.0, zorder=3)

    title_lines = wrap_lines(scene['title'], width=20)
    ty = H_in - 3.6
    for line in title_lines:
        glow(ax, left_cx, ty, line, WHITE, 26, weight='black')
        ty -= 1.2

    ax.text(left_cx, ty - 0.5, scene['icon_txt'],
            ha='center', va='center', fontsize=11,
            color=accent, fontweight='bold',
            fontfamily='DejaVu Sans Mono',
            bbox=dict(boxstyle='round,pad=0.3', facecolor=accent + '18',
                      edgecolor=accent + '44'), zorder=5)

    # Progress dots along bottom of left panel
    total = len(SCENES)
    dot_w = (LEFT - 1.2) / (total - 1)
    for k in range(total):
        col = accent if k == idx else MUTED
        ax.plot(0.6 + k * dot_w, 0.6, 'o',
                color=col, ms=5 if k == idx else 3, zorder=5)

    # ── right panel — bullet cards ──────────────────────────────────────────
    rx0 = LEFT + 0.6
    rx1 = W_in - 0.6
    rw  = rx1 - rx0

    card_bg(ax, rx0, 0.6, rw, H_in - 1.2, CARD, accent + '33')

    by = H_in - 1.3
    for bullet in scene['bullets']:
        ax.plot(rx0 + 0.5, by + 0.06, 'o', color=accent, ms=6, zorder=5)
        blines = wrap_lines(bullet, width=42)
        for j, bline in enumerate(blines):
            ax.text(rx0 + 0.9, by - j * 0.5, bline,
                    ha='left', va='center', fontsize=16,
                    color=WHITE if j == 0 else DIM, zorder=5)
        by -= 0.55 + (len(blines) - 1) * 0.5 + 0.65

    # ── bottom branding ──────────────────────────────────────────────────────
    ax.text(W_in / 2, 0.28, 'SpaceX Starship  ·  Flight 16  ·  Dec 2026',
            ha='center', va='center', fontsize=10, color=MUTED, zorder=5)

    fname = f"{scene['slug']}_16x9.png"
    path  = os.path.join(OUT_16x9, fname)
    fig.savefig(path, dpi=100, bbox_inches='tight', facecolor=BG)
    plt.close(fig)
    print(f'  {fname}')
    return fname


if __name__ == '__main__':
    print(f'Generating {len(SCENES)} × 9:16 scene cards → {OUT}')
    for i, scene in enumerate(SCENES):
        render_scene(scene, i)

    print(f'\nGenerating {len(SCENES)} × 16:9 scene cards → {OUT_16x9}')
    for i, scene in enumerate(SCENES):
        render_scene_16x9(scene, i)

    print(f'\nDone. {len(SCENES) * 2} PNGs written total.')
