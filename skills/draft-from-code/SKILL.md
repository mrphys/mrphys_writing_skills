---
name: draft-from-code
description: Draft the Methods (and the results-based parts of Results) of an mrphys manuscript from the author's notes plus the project's code repositories and results files, with the level of detail calibrated on similar group papers, with a provenance record for every detail, and generate reproducible scripts that make journal-standard figures and booktabs tables. Use when the user asks to write Methods from the code, describe the training/pipeline, or make figures or tables from results, or when the paper's CLAUDE.md lists code or results.
---

# Draft Methods, figures and tables from code and results

Paths are relative to this skill's directory. The paper repository syncs to Overleaf and co-authors, so
treat everything you write there as published.

## Before starting
1. Read the paper's `CLAUDE.md`, especially "Code and results". If it names no code repository or no
   results file needed for the request, ask for it in one question.
2. Follow the "Before writing" steps of `../draft-section/SKILL.md` (style guide, category file, venue
   file, exemplars). For figures or tables also read `../../references/figures-tables.md`.
3. Pin down each code repository listed under `code:` (often several: e.g. training on a remote GPU
   machine, testing and analysis locally). Refer to each by its `name:` from here on.
   - Local clone: `git -C <path> rev-parse --short HEAD` and `git -C <path> status --porcelain`. If the
     tree has uncommitted changes, or HEAD differs from its `commit:`, tell the user before going on:
     the paper must describe one known version of each repository.
   - Copy of a remote repository (`origin:` copied from a host): read it, never run it. If it has no
     `.git`, take the hash from its `commit:`; if none is given, ask the author to run
     `git rev-parse HEAD` on the remote machine, and meanwhile record the source as
     `<name>@unknown`. Do not connect to the remote machine yourself.
   - GitHub URL: clone it into a temporary directory **outside** the paper repository
     (`git clone <url> <tmp>`, then check out the `commit:` if given) and record the hash.
4. Find each repository's environment: its `environment:` command, otherwise the repo's `.venv`, conda
   environment, `requirements*.txt`, `pyproject.toml` or lock file. Copies of remote repositories have
   none (`environment: none`). If it is still unclear for a repository you need to run, ask.

## Data safety (applies throughout)
- Never copy patient images, masks, raw data, per-case results or clinical records into the paper
  repository. Scripts there read them in place. Only figures, tables and text go into the paper repo.
- No identifiers (names, hospital numbers, dates, case IDs) in figures, file names, tables, captions,
  LaTeX comments or `notes/`. Relabel cases.
- Run code only in a local repository's own environment, never in a copy of a remote one. Read-only
  commands and the paper's own plotting and table scripts are fine. **Never start training**, and do not run inference or analysis scripts of the
  code repo without asking. Never edit the code repository.
- Make sure the paper's `.gitignore` excludes data files; if it does not, propose adding
  `*.nii* *.dcm *.h5 *.hdf5 *.npy *.npz *.mat *.pkl *.pt *.pth *.ckpt *.csv data/` (allow a specific
  aggregate `.csv` back in only if the user wants it).

## A. Methods from code
The author decides what the Methods say and how much detail they give; the code supplies the exact
values. Code alone does not show what matters to the paper, so do not draft from code alone.

1. **Get the author's notes.** Read `notes/methods.md` (or the file `methods notes:` in `CLAUDE.md`
   names). If there are none, say that a few lines of notes give a much better draft, point to
   `../../templates/methods-notes.md`, and offer two routes:
   - the author writes notes from the template into `notes/methods.md` (recommended); or
   - you write an **outline** (not prose) from the code and similar papers into `notes/methods.md`, in
     the template's format, for the author to edit; draft only after they confirm it.
   Draft from code without notes only if the user insists, and then say that the level of detail is
   your guess.
2. **Calibrate the level of detail** from similar papers, in this order:
   - papers listed under `similar papers:` in `CLAUDE.md` (local PDF or `.tex`, arXiv ID or DOI): read
     their Methods and the Results parts being drafted;
   - the Methods exemplars for the category, `../../references/exemplars/<category>/methods-*.md`
     (if the category has none, the other category's);
   - if the plugin's `../../corpus/` exists (maintainers only; it is git-ignored), 1–2 papers of the
     same category and venue from `corpus/index.csv`.
   Note for each: subsections and their order, how many sentences each pipeline stage gets, which
   details are in the main text and which in Supporting Information, and how hyperparameters and
   software are reported. Use these papers for structure and depth only; do not copy their wording.
3. **Write a detail plan** in a few lines at the top of `notes/methods.md` (under the author's notes,
   marked as yours): per subsection, what goes in the main text, what goes in Supporting Information,
   and what is left out. The author's notes win over the similar papers. Show the plan to the user
   with the draft.
4. Map each repository for its `role:`: README, entry points (train, predict, evaluate), configuration
   files, launch or job scripts, and the saved configuration or log of the run the paper reports (its
   `run:`). Take each detail from the repository that did that step: training details from the training
   repository, inference, post-processing and metrics from the testing repository. If the pipeline is
   built on a framework (e.g. nnU-Net, MONAI), note the framework, its version and its plan or config
   file; describe what the paper changed and cite the framework for the rest.
   When the work is split across repositories, also check the hand-over between them, and report any
   mismatch to the user: the testing code loads the model the reported run produced (weights file,
   run name), and pre-processing at inference (resampling, normalisation, cropping, input channels)
   matches training.
   In copies of remote repositories, paths and hostnames point to the remote machine and will not
   resolve here. Read them for meaning (which dataset, split file or run they refer to); never put them
   in the paper. If a config or log the paper needs is only on the remote machine, ask the author to
   copy it.
5. Extract each detail below that applies, **exactly as written in the code**, no rounding or unit
   changes (write `3e-4` as $3\times10^{-4}$, not "about 0.0003"). Extract all of them even if the plan
   leaves some out: the provenance file is the full record.
   - stages of the pipeline and the decision logic between them (thresholds, rules, fall-backs)
   - inputs: channels, image size, resampling, normalisation, cropping, frames or slices used
   - architecture: network type, depth, channels, number of parameters if logged
   - loss (with weights), optimiser and its settings, learning rate and schedule, epochs (planned and
     actually run), early stopping, batch size, checkpoint selection
   - data: datasets, splits as counts (training/validation/testing), how the split was made, seeds
   - augmentations, each with its parameter values and probability
   - post-processing (largest connected component, hole filling, label corrections)
   - metrics and statistics as implemented (e.g. which HD percentile, which ICC form, test used)
   - software versions (Python, framework, key packages) for each repository, from its lock file or
     `<env> -m pip list` / `conda list`. For a copy of a remote repository with unpinned requirements,
     ask the author for `pip freeze` (or `conda list`) from the remote environment, or leave a `\todo`.
     If training and testing used different versions, report both. Hardware and training time only if
     a log records them
6. Where the value comes from matters. Prefer, in order: the saved config or log of the reported run >
   arguments in its launch script > config file > defaults in the code > library defaults (give the
   library version). If two sources disagree, or the code disagrees with the author's notes, report both
   to the user rather than choosing.
7. Write `notes/code-provenance.md` in the paper repo: one table row per detail with **Detail | Value |
   Source** (`<name>@<short hash>:<path>:<line>`) **| Kind** (run log, launch args, config, code default,
   library default) **| Used in** (section file, Supporting Information, or "not reported"). Add a header
   line per repository: name, role, path, origin (local or copied from which host), commit and
   date read. Keep it current when you redraft.
8. Draft the Methods following the notes, the detail plan and the writing rules of
   `../draft-section/SKILL.md`. Copy values from the provenance file only. After each sentence that
   states a code-derived value, add a LaTeX comment on the same line:
   `% src: <name>@<hash>:<path>:<line>`. Details the plan sends to Supporting Information go in a table
   there, with the same sources in comments.
9. The code does not settle these, so take them from the author's notes or write `\todo{}`, and never
   fill them in yourself: ground-truth annotators and their experience, review of labels, ethics
   committee, approval reference and date, consent, recruitment and inclusion criteria, demographics and
   clinical data, scanner and acquisition parameters, hardware and training time when not logged, and
   **the reason for each design choice** unless the notes or a code comment state it.

## B. Figures and tables from results
1. Read the author's notes for the Results (`notes/results.md`) and the Results of the similar papers
   from step A.2: they decide which comparisons matter and what goes in the main text or Supporting
   Information. Inspect each results file in place with the environment of a local repository (usually
   the one that made it): columns, number of rows,
   missing values, units. Print only summaries, not per-case rows. If neither the request nor the notes
   say which figures and tables to make, propose the category defaults from `../../references/figures-tables.md` (for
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
4. Run both scripts with the environment of a local repository (usually the testing or analysis one),
   e.g. `<env python> scripts/make_figures.py`, from the paper repo. If a needed result does not exist (e.g. per-case volumes), say which script in the code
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
3. Tell the user: what was drafted or generated, the detail plan used, the commit(s) described,
   code details left out of the text or moved to Supporting Information, conflicts between sources
   (including mismatches between training and testing repositories), missing commits of remote copies,
   every `\todo` left in, how to rerun the scripts (exact command), and anything you did not run.
