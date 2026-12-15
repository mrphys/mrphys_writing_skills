# Figures and tables: production standards

Defaults for figures and tables made by scripts (skill `draft-from-code`), and checked by `style-review`.
Captions and in-text references follow `style-guide.md` §8. The more specific source wins: the paper's
`CLAUDE.md` > `venues/<venue>.md` > category file > this file. `templates/figure_style.py` implements the
defaults below; change its constants, not individual figures, when a venue differs.

## Figures
- **Files:** vector PDF for plots and diagrams. Raster (PNG or TIFF) only for figures that are mostly
  images, at **≥300 dpi at final print size** (the helper uses 600). Fonts embedded (TrueType). Some
  journals want each figure as a separate file; keep one file per figure in `figures/`.
- **Size:** make each figure at its final printed width so nothing is rescaled: single column 90 mm,
  one-and-a-half 140 mm, full width 190 mm (Elsevier; use the venue's widths if different). Include it
  with `\includegraphics[width=\linewidth]{figures/<name>.pdf}` or `\textwidth` to match.
- **Fonts:** one sans-serif family (Arial/Helvetica) in every figure, 7–9 pt at final size, never below
  6 pt. Same size for the same role across figures (axis labels, tick labels, panel labels).
- **Panel labels:** bold upper-case A, B, C at the top left, matching the captions' A), B).
- **Lines:** ≥0.5 pt. Axis labels name the quantity and the unit in parentheses: "EDV (mL)".
- **Colour:** colour-blind-safe. Categorical: Okabe-Ito. Sequential: viridis or cividis. Diverging:
  a blue-orange or blue-red map centred on zero. Never rely on red versus green, and never use rainbow
  (jet). Where colour carries meaning, also vary marker or line style so a greyscale print still works.
  Keep the same colour for the same method or structure in every figure.
- **MR images:** greyscale, no interpolation, the same window/level for images that are compared
  (state it in the caption). Any non-linear adjustment (gamma, histogram equalisation) must be stated in
  the caption. Crop to the region of interest. No burned-in text from the scanner.
- **Abbreviations** in figures are exactly the forms in the paper's `CLAUDE.md` and are defined in the
  caption.
- **No titles on the figure itself:** the caption carries the title.

## Tables
- **booktabs:** `\toprule`, `\midrule`, `\bottomrule`; **no vertical rules, no shading, no bold
  rows**. Needs `\usepackage{booktabs}` in the preamble.
- Scripts write only the `tabular` to `tables/<name>.tex`. The `table` environment, caption and label
  stay in the section `.tex`, so co-authors edit captions in the manuscript:
  `\begin{table}\centering\caption{...}\label{tab:...}\input{tables/<name>}\end{table}`.
- Units in the column header, not in the cells: "EDV (mL)". The same number of decimal places within a
  column, chosen in the script (DSC 2, volumes in mL 1 or 0, EF in % 1, distances in mm 1). Results are
  rounded only by the script, never by hand.
- Summary statistic as in style-guide §9: mean ± SD (spaces around ±); median [IQR] for skewed data,
  written as median [Q1–Q3]. Use the bracket style the paper's `CLAUDE.md` or venue gives.
- Minus signs as `$-$`. Notes (abbreviations, tests, significance symbols) go below the table.
- Do not repeat in a table what a figure already shows, and vice versa.

## Data safety
- Figures and tables are the only data products that go into the paper repository. Raw images, masks,
  per-case files and clinical records stay where they are; scripts read them in place.
- No patient names, hospital numbers, dates, scanner IDs or case IDs that could be traced back, in
  figures, file names, table cells, captions or LaTeX comments. Relabel cases ("Case A", "best",
  "median", "worst"). Public challenge IDs (e.g. ACDC `patient001`) are fine but not needed.
- Saved files carry no identifying metadata (the helper strips it). Check rendered figures for
  burned-in text and overlays before committing.

## Category defaults

### Segmentation (with `styles/segmentation.md`)
1. **Example cases:** best, median and worst test cases by DSC (mean DSC over structures per case, unless
   the paper defines otherwise; state the rule in the caption). Rows = cases, columns = image, manual
   contours, predicted contours (one column per compared method), at ED and ES. Same contour colour per
   structure in every panel.
2. **Accuracy table:** DSC and HD (and MSD if used) per structure and phase, per method.
3. **Agreement with manual analysis:** Bland-Altman plots for the clinical quantities (EDV, ESV, EF,
   mass, per ventricle), with bias and limits of agreement drawn and labelled; a table with bias, limits
   of agreement and ICC. Name the ICC form (e.g. two-way, absolute agreement, single measures) and the
   software that computed it. Add human intra- and inter-observer variability as reference rows when
   available.
4. **Distributions** (optional): box or strip plots of DSC per structure, showing every case.
5. **Processing time** per examination against manual analysis time.

### Reconstruction (with `styles/reconstruction.md`)
Representative images (best, median and worst where a test set is used) with the same window/level,
image-quality scores and Bland-Altman plots against the reference standard.
