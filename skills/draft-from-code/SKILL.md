---
name: draft-from-code
description: Draft the Methods (and the results-based parts of Results) of an mrphys manuscript from the project's code repositories and results files, with a provenance record for every detail, and generate reproducible scripts that make journal-standard figures and booktabs tables. Use when the user asks to write Methods from the code, describe the training/pipeline, or make figures or tables from results, or when the paper's CLAUDE.md lists code or results.
---

# Draft Methods, figures and tables from code and results

Paths are relative to this skill's directory. The paper repository syncs to Overleaf and co-authors, so
treat everything you write there as published.

## Before starting
1. Read the paper's `CLAUDE.md`, especially "Code and results". If it names no code repository or no
   results file needed for the request, ask for it in one question.
2. Follow the "Before writing" steps of `../draft-section/SKILL.md` (style guide, category file, venue
   file, exemplars). For figures or tables also read `../../references/figures-tables.md`.
3. Pin down each code repository:
   - Local path: `git -C <repo> rev-parse --short HEAD` and `git -C <repo> status --porcelain`. If the
     tree has uncommitted changes, or HEAD differs from the `commit:` in `CLAUDE.md`, tell the user
     before going on: the paper must describe one known version.
   - GitHub URL: clone it into a temporary directory **outside** the paper repository
     (`git clone <url> <tmp>`, then check out the `commit:` if given) and record the hash.
4. Find the code environment: the `environment:` command in `CLAUDE.md`, otherwise the repo's `.venv`,
   conda environment, `requirements*.txt`, `pyproject.toml` or lock file. If it is still unclear, ask.

## Data safety (applies throughout)
- Never copy patient images, masks, raw data, per-case results or clinical records into the paper
  repository. Scripts there read them in place. Only figures, tables and text go into the paper repo.
- No identifiers (names, hospital numbers, dates, case IDs) in figures, file names, tables, captions,
  LaTeX comments or `notes/`. Relabel cases.
- Run code only in the code repo's own environment. Read-only commands and the paper's own plotting and
  table scripts are fine. **Never start training**, and do not run inference or analysis scripts of the
  code repo without asking. Never edit the code repository.
- Make sure the paper's `.gitignore` excludes data files; if it does not, propose adding
  `*.nii* *.dcm *.h5 *.hdf5 *.npy *.npz *.mat *.pkl *.pt *.pth *.ckpt *.csv data/` (allow a specific
  aggregate `.csv` back in only if the user wants it).

## A. Methods from code
1. Map the repository: README, entry points (train, predict, evaluate), configuration files, launch or
   job scripts, and the saved configuration or log of the run the paper reports (`run:` in `CLAUDE.md`).
   If the pipeline is built on a framework (e.g. nnU-Net, MONAI), note the framework, its version and
   its plan or config file; describe what the paper changed and cite the framework for the rest.
2. Extract each detail below that applies, **exactly as written in the code**, no rounding or unit
   changes (write `3e-4` as $3\times10^{-4}$, not "about 0.0003"):
   - stages of the pipeline and the decision logic between them (thresholds, rules, fall-backs)
   - inputs: channels, image size, resampling, normalisation, cropping, frames or slices used
   - architecture: network type, depth, channels, number of parameters if logged
   - loss (with weights), optimiser and its settings, learning rate and schedule, epochs (planned and
     actually run), early stopping, batch size, checkpoint selection
   - data: datasets, splits as counts (training/validation/testing), how the split was made, seeds
   - augmentations, each with its parameter values and probability
   - post-processing (largest connected component, hole filling, label corrections)
   - metrics and statistics as implemented (e.g. which HD percentile, which ICC form, test used)
   - software versions (Python, framework, key packages) from the lock file or
     `<env> -m pip list` / `conda list`; hardware and training time only if a log records them
3. Where the value comes from matters. Prefer, in order: the saved config or log of the reported run >
   arguments in its launch script > config file > defaults in the code > library defaults (give the
   library version). If two sources disagree, report both to the user rather than choosing.
4. Write `notes/code-provenance.md` in the paper repo: one table row per detail with **Detail | Value |
   Source** (`<repo>@<short hash>:<path>:<line>`) **| Kind** (run log, launch args, config, code default,
   library default) **| Used in** (section file). Add a header line with each repository, commit and
   date read. Keep it current when you redraft.
5. Draft the Methods following the writing rules of `../draft-section/SKILL.md`. Copy values from the
   provenance file only. After each sentence that states a code-derived value, add a LaTeX comment on
   the same line: `% src: <repo>@<hash>:<path>:<line>`. Put long hyperparameter lists in Supporting
   Information as a table, with the same sources in comments.
6. The code does not settle these, so write `\todo{}` and never fill them in yourself: ground-truth
   annotators and their experience, review of labels, ethics committee, approval reference and date,
   consent, recruitment and inclusion criteria, demographics and clinical data, scanner and acquisition
   parameters (unless the user points to a summary), hardware and training time when not logged, and
   **the reason for each design choice** unless a code comment or the user states it.

## B. Figures and tables from results
1. Inspect each results file in place with the code environment: columns, number of rows, missing
   values, units. Print only summaries, not per-case rows. If the request does not say which figures and
   tables to make, propose the category defaults from `../../references/figures-tables.md` (for
   segmentation: best/median/worst cases by DSC, accuracy table, Bland-Altman plots and agreement table
   with ICC, optional DSC distributions, processing time) and ask which to make.
2. Copy `../../templates/figure_style.py` to the paper's `scripts/figure_style.py` if it is not there,
   and set its widths and font size from the venue and `CLAUDE.md`.
3. Write `scripts/make_figures.py` and `scripts/make_tables.py` in the paper repo:
   - input paths as constants at the top, each overridable by an environment variable; no data inside
     the scripts
   - one function per figure or table, named after its output file; deterministic (fixed seeds)
   - selection rules written in code (e.g. how best/median/worst are chosen), never hand-picked IDs
   - figures through `figure_style.save()` into `figures/`; tables through `figure_style.write_table()`
     into `tables/`; abbreviations and labels exactly as in `CLAUDE.md`
   - compute statistics with a named package (e.g. SciPy, pingouin) and print its version, or read them
     from the code repo's own results; state the summary statistic and normality test used
   - `make_tables.py` also writes `notes/results-numbers.md`: every number the Results text quotes,
     formatted as in the tables, with the file it came from. Results prose takes numbers from there only.
4. Run both scripts with the code environment, e.g. `<env python> scripts/make_figures.py`, from the
   paper repo. If a needed result does not exist (e.g. per-case volumes), say which script in the code
   repo would produce it and ask before running anything there.
5. Check every output: look at each figure (fonts readable at print size, labels and units, colours,
   no identifiers or burned-in text, panels match the captions); check each table against
   `../../references/figures-tables.md`; confirm `\usepackage{booktabs}` is in the preamble or tell the
   user to add it.
6. Put them in the manuscript: `\includegraphics[width=\linewidth]{figures/<name>.pdf}`, and tables as
   `\begin{table}…\caption{…}\label{tab:…}\input{tables/<name>}\end{table}`. Write captions per the
   style guide and venue. Draft the results paragraphs with `../draft-section/SKILL.md`, quoting numbers
   from `notes/results-numbers.md`.

## After writing
1. Run `python3 ../../scripts/lint_tex.py <edited .tex files>` and fix what it reports.
2. Run `git status` in the paper repo. Only `sections/`, `figures/`, `tables/`, `scripts/` and `notes/`
   should have changed; no data files. Stop and tell the user if anything else appears.
3. Tell the user: what was drafted or generated, the commit(s) described, conflicts between sources,
   every `\todo` left in, how to rerun the scripts (exact command), and anything you did not run.
