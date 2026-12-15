# Methods notes (copy to the paper's `notes/methods.md`)

Short notes are enough: bullet points, half-sentences. They tell draft-from-code what the Methods must
say and how much detail to give; it takes the exact values (learning rates, augmentation ranges, splits,
versions) from the code, so you don't need to look them up. Delete the prompts you don't need.

## Overview
- The pipeline in one or two sentences, and the figure that shows it (if any):
- What a reader must understand to follow the Results:

## Subsections, in order
For each one: what it must say, the level of detail, and what goes to Supporting Information or is left
out. Example:
- **Training data**: public datasets A and B, split by centre; full dataset table in SI.
- **Network and training**: framework defaults (e.g. nnU-Net 2D), cite it and say only what we changed;
  hyperparameters in SI.
- **New augmentation**: our contribution, describe fully (what it mimics, parameters, why).
- **Decision rule between models**: in full; this is the core of the paper.
- **Statistics**: DSC, HD, Bland–Altman and ICC against manual segmentation; median [IQR].

## Why we made the main design choices
The code cannot tell Claude this. One line per choice: "loss X because the structures are small",
"2D rather than 3D because slices are misaligned", ...

## Things the code does not contain
- Ground truth: who segmented, their experience, any review:
- Ethics: committee, reference, date; consent or waiver:
- Cohort: inclusion criteria, n, demographics source:
- Acquisition: scanner, field strength, sequence, key parameters (or where to find them):
- Hardware and training time (if not in the logs):

## Leave out
- Things in the code that should not appear (debug options, abandoned experiments, internal names):

## Similar papers to match (optional)
- Group or venue papers whose Methods have the depth you want (also list them under `similar papers:`
  in `CLAUDE.md`):
