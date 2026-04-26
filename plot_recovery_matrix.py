from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import gridspec

DATA_FILE = Path("selected_recovery_categories.csv")
OUTPUT_FILE = Path("lockdown_recovery_matrix.png")


def shorten_text(text, max_len=46):
    text = str(text)
    if len(text) <= max_len:
        return text
    return text[: max_len - 1].rstrip() + "…"


def main():
    df = pd.read_csv(DATA_FILE)

    labels = [
        f"{code}  {shorten_text(description)}"
        for code, description in zip(df["Code"], df["Description"])
    ]

    heatmap_values = df[
        [
            "pct_2020-21_vs_2019",
            "pct_2021-22_vs_2019",
            "pct_2023-24_vs_2019",
        ]
    ].to_numpy()

    baseline = df["Admissions_2019-20"].to_numpy()
    baseline_thousands = np.round(baseline / 1000).astype(int)
    max_abs = max(abs(np.nanmin(heatmap_values)), abs(np.nanmax(heatmap_values)), 60)
    n_rows = len(df)

    fig = plt.figure(figsize=(18, 13.5))
    gs = gridspec.GridSpec(1, 2, width_ratios=[2.4, 3.2], wspace=0.08)
    left_ax = fig.add_subplot(gs[0, 0])
    heat_ax = fig.add_subplot(gs[0, 1])

    left_ax.set_xlim(-0.28, 1.22)
    left_ax.set_ylim(n_rows - 0.5, -0.5)
    left_ax.axis("off")

    for row in range(n_rows):
        if row % 2 == 0:
            left_ax.axhspan(row - 0.5, row + 0.5, color="#f7f7f7", zorder=0)
            heat_ax.axhspan(row - 0.5, row + 0.5, color="#f7f7f7", zorder=0)

    for row, (label, value) in enumerate(zip(labels, baseline_thousands)):
        left_ax.text(0.00, row, label, va="center", ha="left", fontsize=9, clip_on=False)
        left_ax.text(
            1.12,
            row,
            f"{value}k",
            va="center",
            ha="right",
            fontsize=9,
            fontweight="bold",
            clip_on=False,
        )

    left_ax.text(
        0.00,
        -1.25,
        "Diagnosis category",
        ha="left",
        va="bottom",
        fontsize=10.5,
        fontweight="bold",
    )
    left_ax.text(
        1.12,
        -1.25,
        "2019–20\nbaseline",
        ha="right",
        va="bottom",
        fontsize=10.5,
        fontweight="bold",
    )
    left_ax.vlines(1.16, -0.5, n_rows - 0.5, color="#777777", linewidth=0.8)

    start = 0
    for group_name, group_df in df.groupby("Group", sort=False):
        end = start + len(group_df)
        y_pos = (start + end - 1) / 2
        left_ax.text(
            -0.20,
            y_pos,
            group_name,
            rotation=90,
            va="center",
            ha="center",
            fontsize=10,
            fontweight="bold",
        )
        if start != 0:
            left_ax.hlines(start - 0.5, -0.28, 1.18, colors="black", linewidth=1.1)
            heat_ax.hlines(start - 0.5, -0.5, 2.5, colors="black", linewidth=1.1)
        start = end

    image = heat_ax.imshow(
        heatmap_values, aspect="auto", cmap="RdBu_r", vmin=-max_abs, vmax=max_abs, zorder=1
    )
    heat_ax.set_yticks(np.arange(n_rows))
    heat_ax.set_yticklabels([""] * n_rows)
    heat_ax.set_xticks(np.arange(3))
    heat_ax.set_xticklabels(
        ["2020–21\nshock", "2021–22\nrecovery", "2023–24\nstatus"], fontsize=10
    )
    heat_ax.tick_params(top=True, bottom=False, labeltop=True, labelbottom=False)

    for row in range(n_rows):
        for col in range(3):
            value = heatmap_values[row, col]
            text_colour = "white" if abs(value) > 32 else "black"
            heat_ax.text(
                col,
                row,
                f"{value:+.0f}%",
                ha="center",
                va="center",
                fontsize=8.2,
                color=text_colour,
                fontweight="bold",
                zorder=2,
            )

    heat_ax.set_xticks(np.arange(-0.5, 3, 1), minor=True)
    heat_ax.set_yticks(np.arange(-0.5, n_rows, 1), minor=True)
    heat_ax.grid(which="minor", color="white", linestyle="-", linewidth=1)
    heat_ax.tick_params(which="minor", bottom=False, left=False)

    for spine in heat_ax.spines.values():
        spine.set_visible(True)
        spine.set_linewidth(0.8)
        spine.set_edgecolor("#666666")

    colorbar = fig.colorbar(image, ax=heat_ax, fraction=0.035, pad=0.025)
    colorbar.set_label("% change vs 2019–20", fontsize=10)

    fig.suptitle(
        "Lockdown Shock and Uneven Recovery of English NHS Hospital Admissions",
        fontsize=15.5,
        fontweight="bold",
        y=0.985,
    )
    fig.text(
        0.5,
        0.959,
        "Primary diagnosis summary categories. Heatmap cells show percentage change relative to 2019–20; the left numeric column shows baseline admissions in thousands.",
        ha="center",
        fontsize=10,
    )
    fig.text(
        0.5,
        0.014,
        "Grouped into rebound, near recovery, still below baseline, and reference categories. Key examples: H25–H28, J20–J22, Z00–Z13.",
        ha="center",
        fontsize=9,
    )

    fig.savefig(OUTPUT_FILE, dpi=220, bbox_inches="tight")
    print(f"Saved {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
