"""Shared figure and table settings for a paper's scripts (mrphys-writing template).

Copy this file into the paper repository as `scripts/figure_style.py`. `make_figures.py` and
`make_tables.py` import it so that every figure and table uses the same fonts, sizes, colours and number
formats. The defaults follow `references/figures-tables.md` in the plugin. Change the constants below when
the venue or the paper's CLAUDE.md asks for something else, and nowhere else.

Needs numpy and matplotlib only.
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent  # the paper repository
FIG_DIR = ROOT / "figures"
TAB_DIR = ROOT / "tables"

MM = 1 / 25.4
# Final printed widths in mm (Elsevier: 90 single column, 140 one-and-a-half, 190 full width).
WIDTH_MM = {"single": 90, "onehalf": 140, "double": 190}
FONT_SIZE = 8  # pt at final print size; nothing smaller than 6 pt

# Okabe-Ito palette: distinguishable with the common colour-vision deficiencies.
OKABE_ITO = {
    "blue": "#0072B2",
    "orange": "#E69F00",
    "green": "#009E73",
    "vermillion": "#D55E00",
    "sky": "#56B4E9",
    "purple": "#CC79A7",
    "yellow": "#F0E442",
    "black": "#000000",
}
PALETTE = [OKABE_ITO[k] for k in ("blue", "orange", "green", "vermillion", "sky", "purple", "black")]
# Contour colours for segmentation overlays (label -> colour). Keep the same mapping in every figure.
LABEL_COLOURS = {"LV": OKABE_ITO["vermillion"], "RV": OKABE_ITO["sky"], "Myo": OKABE_ITO["yellow"]}


def setup(font_size=FONT_SIZE):
    """Apply the house figure style. Call once at the top of make_figures.py."""
    small = font_size - 1
    mpl.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
        "mathtext.fontset": "dejavusans",
        "font.size": font_size,
        "axes.titlesize": font_size,
        "axes.labelsize": font_size,
        "xtick.labelsize": small,
        "ytick.labelsize": small,
        "legend.fontsize": small,
        "legend.frameon": False,
        "axes.linewidth": 0.6,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "lines.linewidth": 1.0,
        "lines.markersize": 3,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.prop_cycle": mpl.cycler(color=PALETTE),
        "image.cmap": "viridis",        # MR images: pass cmap="gray" explicitly
        "image.interpolation": "none",  # show pixels as acquired
        "pdf.fonttype": 42,             # embed TrueType fonts so text stays editable
        "ps.fonttype": 42,
        "savefig.dpi": 600,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.02,
    })


def figsize(width="single", height_mm=None, aspect=0.75):
    """Figure size in inches for a final printed width ('single', 'onehalf', 'double' or mm)."""
    w_mm = WIDTH_MM[width] if isinstance(width, str) else float(width)
    h_mm = height_mm if height_mm is not None else w_mm * aspect
    return (w_mm * MM, h_mm * MM)


def panel_label(ax, letter, x=-0.12, y=1.02):
    """Bold upper-case panel label (A, B, ...) at the top left of an axes."""
    ax.text(x, y, letter, transform=ax.transAxes, fontweight="bold", va="bottom", ha="right")


def save(fig, name, raster=False, dpi=600):
    """Save to figures/<name>.pdf (vector), or figures/<name>.png at `dpi` if raster=True.

    Metadata that could identify a machine, user or date is not written. Use raster only for figures
    that are mostly images; images inside a PDF keep their own resolution.
    """
    FIG_DIR.mkdir(exist_ok=True)
    if raster:
        path = FIG_DIR / f"{name}.png"
        fig.savefig(path, dpi=max(dpi, 300), metadata={"Software": None})
    else:
        path = FIG_DIR / f"{name}.pdf"
        fig.savefig(path, metadata={"Creator": None, "Producer": None, "CreationDate": None})
    plt.close(fig)
    print(f"wrote {path.relative_to(ROOT)}")
    return path


def show_image(ax, image, contours=None, crop=None):
    """Show a 2D MR image in grey with optional label contours, and no axes or text.

    contours: {label: 2D boolean mask}; colours come from LABEL_COLOURS.
    crop: (row0, row1, col0, col1) to show only the region of interest.
    """
    if crop is not None:
        r0, r1, c0, c1 = crop
        image = image[r0:r1, c0:c1]
        contours = {k: m[r0:r1, c0:c1] for k, m in (contours or {}).items()}
    ax.imshow(image, cmap="gray")
    for label, mask in (contours or {}).items():
        ax.contour(mask.astype(float), levels=[0.5], colors=[LABEL_COLOURS.get(label, "white")],
                   linewidths=0.8)
    ax.set_axis_off()


def bland_altman(ax, reference, test, units="", label_lines=True):
    """Bland-Altman plot of test - reference against their mean. Returns (bias, lower LOA, upper LOA)."""
    reference = np.asarray(reference, float)
    test = np.asarray(test, float)
    mean = (reference + test) / 2
    diff = test - reference
    bias = diff.mean()
    sd = diff.std(ddof=1)
    lo, hi = bias - 1.96 * sd, bias + 1.96 * sd
    ax.scatter(mean, diff, s=6, color=OKABE_ITO["blue"], linewidths=0)
    for y, style in ((bias, "-"), (lo, "--"), (hi, "--")):
        ax.axhline(y, color="0.3", linestyle=style, linewidth=0.7)
    if label_lines:
        x = ax.get_xlim()[1]
        for y, txt in ((bias, f"bias {bias:.1f}"), (lo, f"−1.96 SD {lo:.1f}"),
                       (hi, f"+1.96 SD {hi:.1f}")):
            ax.text(x, y, txt, ha="right", va="bottom", fontsize=mpl.rcParams["xtick.labelsize"])
    u = f" ({units})" if units else ""
    ax.set_xlabel(f"Mean{u}")
    ax.set_ylabel(f"Difference{u}")
    return bias, lo, hi


# ---- Numbers and tables -------------------------------------------------------------------------

def num(x, dp):
    """Format one number with a fixed number of decimal places and a proper minus sign."""
    s = f"{x:.{dp}f}"
    return s.replace("-", "$-$", 1) if s.startswith("-") else s


def mean_sd(values, dp):
    """'0.92 $\\pm$ 0.03' (spaces around the plus-minus sign, as in the style guide)."""
    v = np.asarray(values, float)
    v = v[~np.isnan(v)]
    return f"{num(v.mean(), dp)} $\\pm$ {num(v.std(ddof=1), dp)}"


def median_iqr(values, dp, brackets="[]"):
    """'0.92 [0.88--0.95]': median and the 25th--75th percentiles."""
    v = np.asarray(values, float)
    v = v[~np.isnan(v)]
    q1, med, q3 = np.percentile(v, [25, 50, 75])
    return f"{num(med, dp)} {brackets[0]}{num(q1, dp)}--{num(q3, dp)}{brackets[1]}"


def latex_escape(text):
    """Escape LaTeX special characters in plain-text cells (not in cells that already hold LaTeX)."""
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"),
                 ("_", r"\_"), ("{", r"\{"), ("}", r"\}")):
        text = text.replace(a, b)
    return text


def write_table(name, header, rows, align=None, notes=None):
    """Write tables/<name>.tex: a booktabs tabular with no vertical rules and no shading.

    The caption and label stay in the section .tex, which wraps this file:
        \\begin{table}\\centering\\caption{...}\\label{tab:...}\\input{tables/<name>}\\end{table}
    header: list of column headings (LaTeX allowed); rows: list of lists of already formatted strings;
    use the string "\\midrule" as a row to separate groups. notes: list of lines printed below the table.
    """
    ncol = len(header)
    align = align or "l" + "c" * (ncol - 1)
    lines = [
        "% Generated by scripts/make_tables.py. Do not edit by hand: change the script and rerun it.",
        f"\\begin{{tabular}}{{{align}}}",
        "\\toprule",
        " & ".join(header) + " \\\\",
        "\\midrule",
    ]
    for row in rows:
        if row == "\\midrule":
            lines.append("\\midrule")
            continue
        if len(row) != ncol:
            raise ValueError(f"{name}: row has {len(row)} cells, header has {ncol}: {row}")
        lines.append(" & ".join(row) + " \\\\")
    lines += ["\\bottomrule", "\\end{tabular}"]
    if notes:
        lines += ["\\par\\vspace{2pt}", "{\\footnotesize " + " ".join(notes) + "\\par}"]
    TAB_DIR.mkdir(exist_ok=True)
    path = TAB_DIR / f"{name}.tex"
    path.write_text("\n".join(lines) + "\n")
    print(f"wrote {path.relative_to(ROOT)}")
    return path
