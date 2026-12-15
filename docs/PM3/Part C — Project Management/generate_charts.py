#!/usr/bin/env python3
"""Generate PM3 sprint burndown charts (Sprints 1-3) and whole-project estimation error chart.

Data sources:
- Jira Scrum board 1 (https://aspirra.atlassian.net, project SCRUM):
  - Sprint 1 (id 1 / id 6): 2026-10-22 to 2026-11-04 (closed 2026-10-28), 16 stories, 46/46 SP
  - Sprint 2 (id 39): 2026-11-12 to 2026-11-28, 15 PM2 tasks (SCRUM-175..189), 48/48 SP
  - Sprint 3 (id 72): 2026-11-29 to 2026-12-19, 16 PM3/PM4 tasks, 48 SP committed (snapshot 2026-12-15)
- Proposal baselines:
  - docs/proposal/09-C9-estimation-and-sprint-plan.md (225 SP across 73 stories)
  - docs/proposal/10-C10-pert-estimation-error.md (PERT E(total) = 249.00 days vs M = 225 days, +10.7%)
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path

import matplotlib as mpl
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

# Visual design tokens (aligned with visual-design-system)
PAPER = "#FFFFFF"
INK = "#16181D"
MUTED = "#5C6169"
GRID = "#E4E6EB"
NAVY = "#1F3A5F"     # Structure accent: actual / total
GREY = "#8A9099"     # Context: planned guideline / product-only reference
BRICK = "#B5482B"    # Signal accent: active snapshot / target projection / alert

OUT_DIR = Path(__file__).resolve().parent / "charts"


def configure_style() -> None:
    mpl.rcParams.update({
        "figure.facecolor": PAPER,
        "axes.facecolor": PAPER,
        "savefig.facecolor": PAPER,
        "font.family": "sans-serif",
        "font.sans-serif": ["Liberation Sans", "DejaVu Sans"],
        "font.size": 8.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 8.5,
        "axes.labelcolor": INK,
        "axes.edgecolor": MUTED,
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.labelsize": 8.0,
        "ytick.labelsize": 8.0,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.major.width": 0.75,
        "ytick.major.width": 0.75,
        "axes.unicode_minus": False,
        "savefig.dpi": 300,
    })


def d(iso: str) -> dt.date:
    return dt.date.fromisoformat(iso)


def style_burndown_axes(ax: plt.Axes, dates: list[dt.date], ymax: int) -> None:
    ax.set_ylim(-2.5, ymax)
    ax.set_xlim(dates[0] - dt.timedelta(hours=12), dates[-1] + dt.timedelta(days=1.1))
    ax.set_ylabel("Remaining Story Points (SP)", labelpad=6)
    ax.yaxis.grid(True, color=GRID, linewidth=0.6, zorder=0)
    ax.set_axisbelow(True)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
    ax.set_xticks(dates)


def add_header_and_footer(fig: plt.Figure, title: str, subtitle: str, source: str) -> None:
    fig.text(0.08, 0.955, title, fontsize=11, fontweight="bold", color=INK, ha="left", va="top")
    fig.text(0.08, 0.902, subtitle, fontsize=8.2, color=MUTED, ha="left", va="top")
    fig.text(0.08, 0.022, source, fontsize=7.3, color=MUTED, ha="left", va="bottom")


def plot_sprint_1() -> Path:
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    fig.subplots_adjust(left=0.11, right=0.95, top=0.80, bottom=0.18)

    start, end = d("2026-10-22"), d("2026-11-04")
    xticks = [d("2026-10-22"), d("2026-10-25"), d("2026-10-28"), d("2026-11-01"), d("2026-11-04")]
    style_burndown_axes(ax, xticks, ymax=56)

    # Planned guideline: 46 SP -> 0 SP
    ax.plot([start, end], [46, 0], linestyle="--", color=GREY, linewidth=1.6, zorder=2)

    # Actual remaining SP from Jira resolutiondate (all 16 stories resolved 2026-10-28)
    actual_dates = [d("2026-10-22"), d("2026-10-27"), d("2026-10-28"), d("2026-11-04")]
    actual_sp = [46, 46, 0, 0]
    ax.plot(actual_dates, actual_sp, color=NAVY, linewidth=2.3, zorder=3)
    ax.scatter([d("2026-10-22"), d("2026-10-28"), d("2026-11-04")], [46, 0, 0], color=NAVY, s=28, zorder=4)

    # Direct series labels placed in open space without crossing lines
    ax.text(d("2026-10-30"), 20.5, "Planned guideline", color=MUTED, fontsize=8.0, rotation=-27, ha="left")
    ax.text(d("2026-10-22") + dt.timedelta(hours=6), 48.2, "Actual remaining: 46 SP committed", color=NAVY, fontsize=8.0, fontweight="bold")
    ax.annotate(
        "Closed early: Oct 28\n46/46 SP Done (7 days ahead)",
        xy=(d("2026-10-28"), 0.8),
        xytext=(d("2026-10-22") + dt.timedelta(hours=14), 7.0),
        fontsize=7.7,
        color=NAVY,
        fontweight="bold",
        arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.8),
    )

    add_header_and_footer(
        fig,
        "Sprint 1 - Foundation: Planned vs. Actual Burndown",
        "Jira Sprint ID 1 / 6 (Closed 2026-10-28) | 16 product stories | 46 / 46 SP completed",
        "Source: Jira Board 1 (Sprint 1/6, SCRUM-101..144) | Estimation error: (46 - 46) / 46 = 0.0%",
    )
    out = OUT_DIR / "sprint-1-burndown.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def plot_sprint_2() -> Path:
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    fig.subplots_adjust(left=0.11, right=0.95, top=0.80, bottom=0.18)

    start, end = d("2026-11-12"), d("2026-11-28")
    xticks = [d("2026-11-12"), d("2026-11-16"), d("2026-11-20"), d("2026-11-25"), d("2026-11-28")]
    style_burndown_axes(ax, xticks, ymax=56)

    # Planned guideline: 48 SP -> 0 SP
    ax.plot([start, end], [48, 0], linestyle="--", color=GREY, linewidth=1.6, zorder=2)

    # Actual remaining SP from Jira resolutiondate:
    # 2026-11-25: 14 SP resolved (SCRUM-175..179, SCRUM-185) -> 34 SP remaining
    # 2026-11-28: 34 SP resolved (SCRUM-180..184, SCRUM-186..189) -> 0 SP remaining
    actual_dates = [d("2026-11-12"), d("2026-11-24"), d("2026-11-25"), d("2026-11-27"), d("2026-11-28")]
    actual_sp = [48, 48, 34, 34, 0]
    ax.plot(actual_dates, actual_sp, color=NAVY, linewidth=2.3, zorder=3)
    ax.scatter([d("2026-11-12"), d("2026-11-25"), d("2026-11-28")], [48, 34, 0], color=NAVY, s=28, zorder=4)

    ax.text(d("2026-11-16"), 33, "Planned guideline", color=MUTED, fontsize=8.0, rotation=-27, ha="left")
    ax.text(d("2026-11-12") + dt.timedelta(hours=6), 50.2, "Actual remaining: 48 SP committed", color=NAVY, fontsize=8.0, fontweight="bold")
    ax.annotate(
        "Nov 25: 34 SP left\n(14 SP Done: PM2-01..05, 11)",
        xy=(d("2026-11-25"), 34),
        xytext=(d("2026-11-19"), 38.5),
        fontsize=7.6,
        color=INK,
        arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.8),
    )
    ax.annotate(
        "Nov 28: 0 SP left\n(48/48 SP Done)",
        xy=(d("2026-11-28"), 0.8),
        xytext=(d("2026-11-20"), 4.0),
        fontsize=7.7,
        color=NAVY,
        fontweight="bold",
        arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.8),
    )

    add_header_and_footer(
        fig,
        "Sprint 2 - Design & DevOps: Planned vs. Actual Burndown",
        "Jira Sprint ID 39 (Epic SCRUM-174) | 15 PM2 tasks | 48 / 48 SP completed on 2026-11-28",
        "Source: Jira Board 1 (Sprint 39, SCRUM-175..189) | Estimation error: (48 - 48) / 48 = 0.0%",
    )
    out = OUT_DIR / "sprint-2-burndown.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def plot_sprint_3() -> Path:
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    fig.subplots_adjust(left=0.11, right=0.95, top=0.80, bottom=0.18)

    start, snap, pm3_due, end = d("2026-11-29"), d("2026-12-15"), d("2026-12-18"), d("2026-12-19")
    xticks = [d("2026-11-29"), d("2026-12-04"), d("2026-12-09"), d("2026-12-15"), d("2026-12-19")]
    style_burndown_axes(ax, xticks, ymax=56)

    # Planned guideline: 48 SP -> 0 SP
    ax.plot([start, end], [48, 0], linestyle="--", color=GREY, linewidth=1.6, zorder=2)

    # Snapshot vertical hairline
    ax.axvline(snap, color=GRID, linewidth=1.2, linestyle="-", zorder=1)
    ax.text(snap - dt.timedelta(hours=6), 1.0, "Snapshot:\nDec 15", color=MUTED, fontsize=7.4, ha="right", va="bottom")

    # Observed actual up to 2026-12-15: 48 SP remaining (0 Done; 19 SP In Progress)
    ax.plot([start, snap], [48, 48], color=NAVY, linewidth=2.4, zorder=3)
    ax.scatter([start, snap], [48, 48], color=NAVY, s=28, zorder=4)

    # Target projection: Dec 15 (48) -> Dec 18 PM3 freeze (15 SP left, 33 SP PM3 burned) -> Dec 19 PM4 (0 SP)
    ax.plot([snap, pm3_due, end], [48, 15, 0], linestyle="--", color=BRICK, linewidth=2.0, zorder=3)
    ax.scatter([pm3_due, end], [15, 0], color=BRICK, s=26, zorder=4, facecolors=PAPER, linewidths=1.5)

    ax.text(d("2026-12-03"), 32, "Planned guideline", color=MUTED, fontsize=8.0, rotation=-24, ha="left")
    ax.text(start + dt.timedelta(hours=8), 50.2, "Actual remaining (Jira): 48 SP", color=NAVY, fontsize=8.0, fontweight="bold")
    ax.annotate(
        "Dec 15: 48 SP left\n(0 Done; 19 SP In Progress)",
        xy=(snap, 48),
        xytext=(d("2026-12-06") + dt.timedelta(hours=12), 41.5),
        fontsize=7.6,
        color=NAVY,
        arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.8),
    )
    ax.annotate(
        "Target projection:\nDec 18 PM3 freeze (15 SP left)\nDec 19 PM4 delivery (0 SP)",
        xy=(pm3_due, 15),
        xytext=(d("2026-12-09") + dt.timedelta(hours=6), 27.5),
        fontsize=7.6,
        color=BRICK,
        fontweight="bold",
        arrowprops=dict(arrowstyle="-", color=BRICK, lw=0.8),
    )

    add_header_and_footer(
        fig,
        "Sprint 3 - Design, DevOps & Final Delivery: Planned vs. Actual Burndown",
        "Jira Sprint ID 72 (Epics SCRUM-190 / SCRUM-191) | 16 tasks | 48 SP committed | Snapshot 2026-12-15",
        "Source: Jira Board 1 (Sprint 72, SCRUM-192..207) | PM3 = 33 SP (due Dec 18), PM4 = 15 SP (due Dec 19)",
    )
    out = OUT_DIR / "sprint-3-burndown.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def plot_estimation_error() -> Path:
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(6.5, 5.5), sharex=True,
        gridspec_kw={"height_ratios": [1, 1], "hspace": 0.30},
    )
    fig.subplots_adjust(left=0.12, right=0.96, top=0.82, bottom=0.14)

    x_idx = [0, 1, 2, 3, 4]
    x_labels = [
        "Start\n(Oct 22)",
        "Sprint 1\n(Oct 28)",
        "Sprint 2\n(Nov 28)",
        "Sprint 3 Now\n(Dec 15)",
        "Sprint 3 Target\n(Dec 19)",
    ]

    # --- Panel A: Per-Sprint Commitment Error (%) & PERT Reference ---
    ax1.axhline(0, color=MUTED, linewidth=0.8, zorder=1)
    ax1.axhline(10.7, color=GREY, linestyle=":", linewidth=1.3, zorder=1)
    ax1.yaxis.grid(True, color=GRID, linewidth=0.6, zorder=0)
    ax1.set_ylim(-118, 28)
    ax1.set_ylabel("Sprint Error (%)", labelpad=6)
    ax1.set_title(
        "A. Per-Sprint Velocity Error: (Completed - Committed) / Committed x 100",
        loc="left", fontsize=8.8, fontweight="bold", color=INK, pad=6,
    )

    obs_x = [1, 2, 3]
    obs_y = [0.0, 0.0, -100.0]
    ax1.plot(obs_x, obs_y, color=NAVY, linewidth=2.1, zorder=3)
    ax1.scatter(obs_x[:2], obs_y[:2], color=NAVY, s=30, zorder=4)
    ax1.scatter([obs_x[2]], [obs_y[2]], color=BRICK, s=34, zorder=4)

    ax1.plot([3, 4], [-100.0, 0.0], linestyle="--", color=BRICK, linewidth=1.8, zorder=3)
    ax1.scatter([4], [0.0], color=BRICK, facecolors=PAPER, linewidths=1.5, s=32, zorder=4)

    ax1.text(0.05, 14.0, "C10 PERT expected vs. M: +10.7% overall (+8.9% on Sprint 1)", fontsize=7.5, color=MUTED)
    ax1.text(1, -11.0, "0.0%\n(46/46 SP)", fontsize=7.5, color=NAVY, ha="center", va="top", fontweight="bold")
    ax1.text(2, -11.0, "0.0%\n(48/48 SP)", fontsize=7.5, color=NAVY, ha="center", va="top", fontweight="bold")
    ax1.text(2.85, -98.0, "-100.0% mid-sprint\n(0/48 SP Done Dec 15)", fontsize=7.4, color=BRICK, ha="right", va="center", fontweight="bold")
    ax1.text(4.08, -2.0, "0.0%\ntarget", fontsize=7.4, color=BRICK, ha="left", va="top", fontweight="bold")

    # --- Panel B: Whole-Project Cumulative Effort Error vs. C9 Baseline (%) ---
    ax2.axhline(0, color=MUTED, linewidth=0.8, zorder=1)
    ax2.yaxis.grid(True, color=GRID, linewidth=0.6, zorder=0)
    ax2.set_ylim(-84, 18)
    ax2.set_ylabel("Cumulative Error (%)", labelpad=6)
    ax2.set_title(
        "B. Whole-Project Cumulative Effort Error vs. C9 Baseline (46 -> 96 -> 145 SP)",
        loc="left", fontsize=8.8, fontweight="bold", color=INK, pad=6,
    )

    tot_x = [0, 1, 2, 3]
    tot_y = [0.0, 0.0, -2.1, -35.2]
    ax2.plot(tot_x, tot_y, color=NAVY, linewidth=2.2, zorder=3)
    ax2.scatter(tot_x[:3], tot_y[:3], color=NAVY, s=28, zorder=4)
    ax2.scatter([tot_x[3]], [tot_y[3]], color=BRICK, s=30, zorder=4)
    ax2.plot([3, 4], [-35.2, -2.1], linestyle="--", color=BRICK, linewidth=1.8, zorder=3)
    ax2.scatter([4], [-2.1], color=BRICK, facecolors=PAPER, linewidths=1.5, s=30, zorder=4)

    prod_x = [0, 1, 2, 3, 4]
    prod_y = [0.0, 0.0, -52.1, -68.3, -68.3]
    ax2.plot(prod_x, prod_y, linestyle="--", color=GREY, linewidth=1.7, zorder=2)
    ax2.scatter(prod_x, prod_y, color=GREY, s=22, zorder=3)

    ax2.text(1.1, 4.5, "Total effort (Product + PM2/3/4)", fontsize=7.5, color=NAVY, fontweight="bold", ha="left")
    ax2.text(2, -9.0, "-2.1%\n(94 vs 96)", fontsize=7.3, color=NAVY, ha="center", va="top")
    ax2.text(3.0, -43.0, "-35.2%\n(Dec 15)", fontsize=7.3, color=BRICK, ha="center", va="top")
    ax2.text(4.0, 4.0, "-2.1% target\n(142 vs 145)", fontsize=7.3, color=BRICK, ha="right", va="bottom", fontweight="bold")
    ax2.text(2, -59.0, "-52.1%", fontsize=7.3, color=MUTED, ha="center", va="top")
    ax2.text(3.95, -78.0, "Product backlog only: -68.3% (PM2/3/4 displaced C9 Sprints 2-3)", fontsize=7.3, color=MUTED, ha="right")

    ax2.set_xlim(-0.25, 4.45)
    ax2.set_xticks(x_idx)
    ax2.set_xticklabels(x_labels, fontsize=7.7)

    add_header_and_footer(
        fig,
        "Whole-Project Estimation Error Over Time (Sprints 1-3)",
        "Formula: Error (%) = ((Actual - Estimated) / Estimated) x 100   |   + underestimated, - overestimated",
        "Sources: Jira Board 1 (Sprints 1/6, 39, 72) & docs/proposal/09-C9, 10-C10 (Snapshot: 2026-12-15)",
    )
    out = OUT_DIR / "estimation-error-over-time.png"
    fig.savefig(out)
    plt.close(fig)
    return out


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    configure_style()
    outputs = [
        plot_sprint_1(),
        plot_sprint_2(),
        plot_sprint_3(),
        plot_estimation_error(),
    ]
    for path in outputs:
        print(f"Generated {path}")


if __name__ == "__main__":
    main()
