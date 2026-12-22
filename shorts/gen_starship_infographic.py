#!/usr/bin/env python3
"""Generate SpaceX Starship Flight 16 infographic PNGs."""

import os
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.patheffects as pe
import numpy as np

OUT = os.path.dirname(os.path.abspath(__file__))

# ── Palette ──────────────────────────────────────────────────────────────────
BG      = '#05050f'
PANEL   = '#0d0d1f'
CARD    = '#141428'
BORDER  = '#1e1e3f'
WHITE   = '#f0f4ff'
DIM     = '#8898bb'
ORANGE  = '#ff6b2b'
CYAN    = '#22d3ee'
GOLD    = '#f5c842'
GREEN   = '#10b981'
VIOLET  = '#7c3aed'
RED     = '#ef4444'

def star_field(ax, n=300, seed=42):
    rng = np.random.default_rng(seed)
    xs = rng.uniform(0, 1, n)
    ys = rng.uniform(0, 1, n)
    sizes = rng.uniform(0.3, 2.5, n)
    alphas = rng.uniform(0.2, 0.9, n)
    for x, y, s, a in zip(xs, ys, sizes, alphas):
        ax.plot(x, y, 'o', color=WHITE, markersize=s, alpha=a,
                transform=ax.transAxes, clip_on=False)

def glow_text(ax, x, y, txt, color, size, weight='bold', ha='center', va='center',
              transform=None):
    kw = dict(ha=ha, va=va, fontsize=size, fontweight=weight, color=color)
    if transform:
        kw['transform'] = transform
    t = ax.text(x, y, txt, **kw)
    t.set_path_effects([
        pe.withStroke(linewidth=size * 0.25, foreground=color + '44'),
        pe.Normal(),
    ])
    return t

def card(ax, x, y, w, h, color=CARD, border=BORDER, radius=0.02):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f'round,pad=0,rounding_size={radius}',
        facecolor=color, edgecolor=border, linewidth=1.2,
        transform=ax.transData, clip_on=False, zorder=2,
    ))

def badge(ax, cx, cy, label, color, size=9):
    ax.text(cx, cy, label,
            ha='center', va='center', fontsize=size, fontweight='bold',
            color=BG,
            bbox=dict(boxstyle='round,pad=0.3', facecolor=color,
                      edgecolor='none', zorder=4),
            zorder=5)

# ══════════════════════════════════════════════════════════════════════════════
# INFOGRAPHIC 1 — Key Facts
# ══════════════════════════════════════════════════════════════════════════════
def make_key_facts():
    fig = plt.figure(figsize=(16, 9), facecolor=BG)
    ax  = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 16); ax.set_ylim(0, 9)
    ax.axis('off')
    ax.set_facecolor(BG)
    star_field(ax)

    # ── gradient header band ────────────────────────────────────────────────
    for i, alpha in enumerate(np.linspace(0.0, 0.18, 60)):
        ax.axhspan(8.95 - i * 0.035, 8.95 - (i - 1) * 0.035,
                   facecolor=CYAN, alpha=alpha, zorder=0)

    # ── title ───────────────────────────────────────────────────────────────
    ax.text(8, 8.35, 'SPACEX  STARSHIP', ha='center', va='center',
            fontsize=38, fontweight='black', color=WHITE,
            fontfamily='DejaVu Sans', zorder=5,
            path_effects=[pe.withStroke(linewidth=6, foreground=CYAN+'55'),
                          pe.Normal()])
    ax.text(8, 7.75, 'FLIGHT 16  ·  DOUBLE CATCH ATTEMPT', ha='center',
            va='center', fontsize=16, fontweight='bold', color=CYAN,
            zorder=5)
    ax.text(8, 7.35, 'December 21, 2026  ·  Starbase, Boca Chica, Texas',
            ha='center', va='center', fontsize=11, color=DIM, zorder=5)

    # divider
    ax.plot([1, 15], [7.05, 7.05], color=BORDER, lw=1.2, zorder=3)
    ax.plot([3.5, 12.5], [7.03, 7.03], color=CYAN, lw=0.6, alpha=0.5, zorder=3)

    # ── 4 stat cards ────────────────────────────────────────────────────────
    stats = [
        ('BOOSTER',       'Version 3\nSuper Heavy', ORANGE),
        ('UPPER STAGE',   'Ship 43',                 CYAN),
        ('CATCH METHOD',  'Mechazilla\nChopsticks',  GOLD),
        ('STATUS',        'Booster ✓\nShip → TBD',   GREEN),
    ]
    xs = [1.0, 4.9, 8.8, 12.7]
    for (label, val, col), x in zip(stats, xs):
        card(ax, x, 5.65, 2.9, 1.2, color=CARD, border=col + '55')
        ax.plot([x, x + 2.9], [6.55, 6.55], color=col, lw=1.5, alpha=0.7, zorder=3)
        ax.text(x + 1.45, 6.68, label, ha='center', va='center',
                fontsize=8.5, fontweight='bold', color=col, zorder=4)
        ax.text(x + 1.45, 6.1, val, ha='center', va='center',
                fontsize=12.5, fontweight='bold', color=WHITE, zorder=4,
                linespacing=1.4)

    # ── what is a double catch? ─────────────────────────────────────────────
    card(ax, 0.8, 1.3, 14.4, 4.1, color=PANEL, border=BORDER)
    ax.text(8, 5.2, 'WHAT IS A DOUBLE CATCH?', ha='center', va='center',
            fontsize=13, fontweight='bold', color=GOLD, zorder=5)

    # step diagram
    steps = [
        ('1', 'LAUNCH',         'Starship lifts off\nfrom Starbase',       ORANGE),
        ('2', 'BOOSTER\nSEPS',  'Super Heavy separates\nat ~70 km',         CYAN),
        ('3', 'BOOSTER\nCATCH', 'Chopsticks grab\nbooster at tower ✓',     GREEN),
        ('4', 'SHIP\nRETURNS',  'Ship 43 reenters\natmosphere',             VIOLET),
        ('5', 'SHIP\nCATCH',    'Chopsticks catch\nShip at tower → TBD',   GOLD),
    ]
    sx = [1.3, 3.9, 6.5, 9.1, 11.7]
    for (num, title, desc, col), x in zip(steps, sx):
        # circle
        circle = plt.Circle((x + 1.1, 4.2), 0.42,
                             color=col, zorder=5, alpha=0.9)
        ax.add_patch(circle)
        ax.text(x + 1.1, 4.2, num, ha='center', va='center',
                fontsize=15, fontweight='black', color=BG, zorder=6)
        ax.text(x + 1.1, 3.6, title, ha='center', va='center',
                fontsize=9, fontweight='bold', color=col, zorder=5,
                linespacing=1.2)
        ax.text(x + 1.1, 2.75, desc, ha='center', va='center',
                fontsize=8, color=DIM, zorder=5, linespacing=1.35)

        # connector arrow
        if x < sx[-1]:
            ax.annotate('', xy=(x + 2.35, 4.2), xytext=(x + 1.55, 4.2),
                        arrowprops=dict(arrowstyle='->', color=BORDER,
                                       lw=1.5), zorder=4)

    # highlight step 3 as done
    ax.add_patch(plt.Circle((sx[2] + 1.1, 4.2), 0.5,
                 color=GREEN, alpha=0.2, zorder=4))

    # ── footer ──────────────────────────────────────────────────────────────
    ax.plot([0.8, 15.2], [1.25, 1.25], color=BORDER, lw=0.8, zorder=3)
    ax.text(8, 0.75, '🚀  SpaceX is rewriting the economics of spaceflight — one catch at a time',
            ha='center', va='center', fontsize=10, color=DIM, zorder=5,
            style='italic')
    ax.text(0.9, 0.3, 'Starbase · South Texas', ha='left', va='center',
            fontsize=8, color=BORDER + 'cc', zorder=5)
    ax.text(15.1, 0.3, 'Dec 21, 2026', ha='right', va='center',
            fontsize=8, color=BORDER + 'cc', zorder=5)

    path = os.path.join(OUT, 'starship_flight16_key_facts.png')
    fig.savefig(path, dpi=150, bbox_inches='tight', facecolor=BG)
    plt.close(fig)
    print(f'Saved: {path}')


# ══════════════════════════════════════════════════════════════════════════════
# INFOGRAPHIC 2 — Milestone Timeline
# ══════════════════════════════════════════════════════════════════════════════
def make_timeline():
    fig = plt.figure(figsize=(16, 9), facecolor=BG)
    ax  = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 16); ax.set_ylim(0, 9)
    ax.axis('off')
    ax.set_facecolor(BG)
    star_field(ax, n=200)

    ax.text(8, 8.4, 'STARSHIP MILESTONES', ha='center', va='center',
            fontsize=32, fontweight='black', color=WHITE, zorder=5,
            path_effects=[pe.withStroke(linewidth=5, foreground=ORANGE + '44'),
                          pe.Normal()])
    ax.text(8, 7.85, 'From first flight to first double catch', ha='center',
            va='center', fontsize=13, color=DIM, zorder=5)
    ax.plot([1, 15], [7.55, 7.55], color=BORDER, lw=1, zorder=3)

    milestones = [
        ('Apr 2023',  'Flight 1',   'First launch.\nVehicle lost\nshortly after.',           RED,    1.4),
        ('Nov 2023',  'Flight 2',   'Reached space.\nStage sep\nachieved.',                  ORANGE, 3.0),
        ('Mar 2024',  'Flight 3',   'First reentry.\nShip survived\nlonger.',                GOLD,   4.6),
        ('Oct 2024',  'Flight 5',   'First booster\ncatch with\nchopsticks! [*]',            GREEN,  6.2),
        ('Dec 2026',  'Flight 16',  'Version 3\nbooster caught.\nDouble catch\nattempted!',  CYAN,   7.8 + 0.6),
    ]

    # timeline spine
    ax.plot([1.4, 13.4], [4.5, 4.5], color=BORDER, lw=2.5, zorder=3,
            solid_capstyle='round')
    ax.plot([1.4, 11.0], [4.5, 4.5], color=ORANGE, lw=2, alpha=0.4, zorder=3,
            solid_capstyle='round')
    ax.plot([11.0, 13.4], [4.5, 4.5], color=CYAN, lw=2.5, alpha=0.9, zorder=3,
            solid_capstyle='round')

    for date, flight, desc, col, cx in milestones:
        is_latest = flight == 'Flight 16'
        r = 0.38 if is_latest else 0.28
        circle = plt.Circle((cx, 4.5), r, color=col,
                            zorder=6, alpha=1.0 if is_latest else 0.85)
        ax.add_patch(circle)
        if is_latest:
            outer = plt.Circle((cx, 4.5), r + 0.12, color=col,
                               zorder=5, alpha=0.25)
            ax.add_patch(outer)

        ax.text(cx, 4.5, '★' if is_latest else '●',
                ha='center', va='center',
                fontsize=14 if is_latest else 10,
                color=BG if not is_latest else BG, zorder=7,
                fontweight='black')

        # above/below alternating
        above = milestones.index((date, flight, desc, col, cx)) % 2 == 0
        ty = 6.3 if above else 2.65
        ay = 4.9 if above else 4.1
        dy = 5.3 if above else 1.8
        ax.plot([cx, cx], [ay, ty - 0.3], color=col, lw=0.8,
                alpha=0.5, zorder=3, linestyle='--')
        ax.text(cx, ty, flight, ha='center', va='center',
                fontsize=10 if not is_latest else 12,
                fontweight='bold', color=col, zorder=5)
        ax.text(cx, ty - 0.5, date, ha='center', va='center',
                fontsize=8, color=DIM, zorder=5)
        ax.text(cx, dy, desc, ha='center', va='center',
                fontsize=8, color=WHITE if is_latest else DIM,
                zorder=5, linespacing=1.4)

    # YOU ARE HERE label
    latest_cx = milestones[-1][4]
    badge(ax, latest_cx, 5.6, '← YOU ARE HERE', CYAN, size=8)

    # footer
    ax.text(8, 0.65, 'Full reusability = lower cost per kg → more missions → Mars',
            ha='center', va='center', fontsize=10, color=DIM, style='italic', zorder=5)
    ax.text(8, 0.25, '#SpaceX  #Starship  #Flight16  #DoubleCache',
            ha='center', va='center', fontsize=9, color=BORDER + 'cc', zorder=5)

    path = os.path.join(OUT, 'starship_flight16_timeline.png')
    fig.savefig(path, dpi=150, bbox_inches='tight', facecolor=BG)
    plt.close(fig)
    print(f'Saved: {path}')


# ══════════════════════════════════════════════════════════════════════════════
# INFOGRAPHIC 3 — Why Reusability Matters (stats)
# ══════════════════════════════════════════════════════════════════════════════
def make_reusability():
    fig = plt.figure(figsize=(16, 9), facecolor=BG)
    ax  = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 16); ax.set_ylim(0, 9)
    ax.axis('off')
    ax.set_facecolor(BG)
    star_field(ax, n=250)

    ax.text(8, 8.4, 'WHY REUSABILITY CHANGES EVERYTHING', ha='center',
            va='center', fontsize=26, fontweight='black', color=WHITE, zorder=5,
            path_effects=[pe.withStroke(linewidth=5, foreground=VIOLET + '55'),
                          pe.Normal()])
    ax.text(8, 7.82, 'Starship  ·  The economics of spaceflight — rewritten', ha='center',
            va='center', fontsize=12, color=DIM, zorder=5)
    ax.plot([1, 15], [7.52, 7.52], color=BORDER, lw=1, zorder=3)

    # cost bar comparison
    rockets = [
        ('Falcon 9\n(partial reuse)', 2700,  ORANGE),
        ('Saturn V\n(expendable)',    65000, RED),
        ('Starship\n(target)',         100,   GREEN),
    ]
    max_cost = 65000
    bx = [2.0, 6.0, 10.5]
    for (name, cost, col), x in zip(rockets, bx):
        bar_h = (cost / max_cost) * 4.2
        card(ax, x, 2.9, 2.6, bar_h, color=col + '22', border=col + '66')
        ax.barh(y=2.9 + bar_h / 2, width=2.6, height=bar_h,
                left=x, color=col, alpha=0.75, zorder=4)
        ax.text(x + 1.3, 2.9 + bar_h + 0.22,
                f'${cost:,}/kg', ha='center', va='bottom',
                fontsize=11, fontweight='bold', color=col, zorder=5)
        ax.text(x + 1.3, 2.55, name, ha='center', va='top',
                fontsize=9, color=DIM, linespacing=1.3, zorder=5)

    ax.text(8, 7.1, '$/kg to orbit', ha='center', va='center',
            fontsize=10, color=DIM, style='italic', zorder=5)
    ax.plot([1, 15], [2.75, 2.75], color=BORDER, lw=1, zorder=3)
    ax.text(1.1, 2.6, '0', ha='left', va='top', fontsize=8, color=DIM, zorder=5)

    # right panel — key facts
    facts = [
        (CYAN,   '2× per day',  'Reuse cadence target'),
        (GOLD,   '100+ tonnes', 'Payload to LEO'),
        (GREEN,  '100 people',  'Crew capacity (Mars config)'),
        (ORANGE, '~$10M',       'Target launch cost'),
        (VIOLET, 'Mars',        'Ultimate destination'),
    ]
    for i, (col, val, label) in enumerate(facts):
        fy = 6.9 - i * 1.0
        card(ax, 13.2, fy - 0.38, 2.5, 0.72, color=CARD, border=col + '55')
        ax.text(13.5, fy, val, ha='left', va='center',
                fontsize=12, fontweight='bold', color=col, zorder=5)
        ax.text(13.5, fy - 0.3, label, ha='left', va='center',
                fontsize=8, color=DIM, zorder=5)

    # bottom quote
    ax.text(8, 0.65,
            '"Make humanity multi-planetary — that is the reason Starship exists."',
            ha='center', va='center', fontsize=10, color=DIM, style='italic', zorder=5)
    ax.text(8, 0.22, '— Elon Musk', ha='center', va='center',
            fontsize=9, color=BORDER + 'dd', zorder=5)

    path = os.path.join(OUT, 'starship_flight16_reusability.png')
    fig.savefig(path, dpi=150, bbox_inches='tight', facecolor=BG)
    plt.close(fig)
    print(f'Saved: {path}')


if __name__ == '__main__':
    make_key_facts()
    make_timeline()
    make_reusability()
    print('\nAll 3 infographics generated.')
