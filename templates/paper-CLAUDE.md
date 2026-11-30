# <Paper short title>

Copy this file into a paper's repository as `CLAUDE.md` and fill it in. The mrphys-writing skills read it.

## Target
- category: <reconstruction | segmentation>   (selects references/styles/<category>.md)
- venue: <mrm | jcmr | nature | clinical | ismrm>   (selects references/venues/<venue>.md when it exists)
- Spelling: <British | American>   (see references/open-questions.md)
- Venue: <e.g. Magnetic Resonance in Medicine — Full Paper>
- Limits: <word limit, figure/table limit, abstract format>
- Citation style: <e.g. numbered, journal's .bst>

## Core claims (what the paper must convince a reviewer of)
1. 
2. 

## Paper-specific notation
<Symbols and terms defined in this paper; these override the group style guide.>

## Files
- Main: `main.tex`; sections in `sections/`
- Bibliography: `refs.bib`
- Figures: `figures/` (made by `scripts/make_figures.py`)
- Tables: `tables/` (made by `scripts/make_tables.py`; needs `\usepackage{booktabs}`)
- Provenance of code-derived details: `notes/code-provenance.md`

## Code and results (read by draft-from-code; delete this section if not used)
Point at the code and results the paper reports. Raw data and images are read where they are and are
never copied into this repository. Write `notes/methods.md` first (template:
`templates/methods-notes.md` in the plugin): your notes decide what the Methods say and how much detail
they give; the code only supplies the exact values.
- methods notes: `notes/methods.md`   (and `notes/results.md` for which results to show)
- similar papers: <1–3 group or venue papers whose Methods/Results depth you want to match: local PDF or
  .tex path, arXiv ID or DOI>
- code:
  - `~/code/<repo>`   (local path preferred; or https://github.com/mrphys/<repo>). Role: <training | inference | analysis>
- commit: <hash or tag of the version the paper describes; default: HEAD of the local clone>
- run: <the trained model or run reported, e.g. `runs/2026-10-02_final/` (its saved config and log)>
- environment: <command that runs Python in the code repo's environment, e.g. `conda run -n <env> python`
  or `~/code/<repo>/.venv/bin/python`>
- results:
  - `<path/to/test_metrics.csv>`: <what one row is and the key columns, e.g. one row per case and
    frame; DSC and HD per structure>
  - `<path/to/volumes.csv>`: <e.g. manual and predicted EDV, ESV, EF, mass per case>
- images: `<path>`: <images and masks for example-case figures; read in place>
- summary statistic: <mean ± SD | median [IQR] | by Shapiro-Wilk per variable>
- figure widths: <e.g. single column 90 mm, full width 190 mm (Elsevier)>

## Status / notes
<What is drafted, what is waiting on results, co-author preferences.>
