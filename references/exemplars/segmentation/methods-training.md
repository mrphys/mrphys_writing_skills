# segmentation · methods training (model development, training and testing)

Verbatim excerpts from group papers (V. Muthurangu / J. Steeden senior authors). Copy the **structure and moves**, not
the content. Where an excerpt predates a group decision, the note says what to do instead. Edits to the
source text are limited to removing conversion artefacts (citation and figure brackets) and the typo fixes
listed for each excerpt.

All excerpts below come from the **peer-reviewed version** of 2303.11676v1: Yao, St. Clair et al., "A Deep
Learning Pipeline for Assessing Ventricular Volumes from a Cardiac MRI Registry of Patients with Single
Ventricle Physiology", Radiology: Artificial Intelligence 2024;6(1):e230132. The text was copy-edited to
the journal's house style (American spelling, "Fig 1", "P less than .05", "(a)" lists, "1.5 T"), so the
"Do differently now" notes list the group's own forms. Conversion artefacts fixed throughout: line-break
hyphens restored ("whole-heart", "end-systolic", "Bland-Altman"), $P_{SAX}$ and BSA$^{1.3}$ subscripts and
superscripts restored.

## Pipeline overview

**Why:** The whole pipeline in one paragraph: stages as an inline list pointing to the pipeline figure,
then software with versions, the code link, and how hyperparameters were chosen, with the details sent to
Supporting Information. Each stage then gets its own subsection ("Stage 1: Cine Stack Extraction", …).

**Do differently now:** Lists as (i), (ii)… (group decision). "Figure 1", not "Fig 1". British spelling
(localisation, optimisation). Code statement in the group wording: "The code is available online at:
https://github.com/mrphys/<repo>".

> The automated pipeline (Fig 1) consists of four stages: (a) cine stack extraction, (b) SAX identification, (c) heart localization and cropping, and (d) ventricular segmentation and derivation of clinical values. DL models were trained using TensorFlow (version 2.12.0; http://www.tensorflow.org) and Keras (version 2.8.0), and the code is publicly available at https://github.com/Ti-Yao/Single-Ventricle-Segmentation-Pipeline. Hyperband optimization was performed for each model to find which hyperparameters (including network depth, numbers of filters, and specific losses) yielded the best validation results (full details in Appendices S2–S4).

## Training data and split

**Why:** Source, number of patients, sites, countries, period, field strengths and vendors in a few
sentences; the split as a slash triplet; the split made at patient level (no leakage) and stratified by
site, with the breakdown in Supporting Information.

**Do differently now:** Field strength as "1.5T and 3T" (group decision). Appendices are "Supporting
Information Table S1" in group papers.

> The training dataset for all DL models (used in stages 2–4) consisted of complete cardiac MRI examinations of 250 patients from the FORCE registry. This retrospective study was approved by each institution’s committee on clinical investigation through a separate application or via reliance agreement, with all examinations de-identified on upload. Patients were scanned at 13 institutions across three countries (the United States, the United Kingdom, and Canada) between November 2007 and December 2022, at both 1.5 and 3.0 T, using three MRI manufacturers. The dataset was split 175/25/50 for training, validation, and testing, respectively. Patients with multiple scans were not split between the training, validation, and testing groups. The patients in the training set were stratified such that the proportion of patients from each site was approximately the same as in the full database (see Appendix S1).

## Ground truth

**Why:** Who segmented (initials, years of experience), the expert review step (how many reviewers, their
experience, how many cases), the software with version, the contouring convention (trabeculae and
papillary muscles), and how contours became training masks. This is the detail reviewers ask for when it
is missing (see `styles/segmentation.md`, "Ground truth").

**Do differently now:** Give the software vendor's location in the venue's form (JCMR: "Circle
Cardiovascular Imaging, Calgary, Canada").

> A clinical researcher with 3.5 years of cardiac imaging experience (N.S.C.) segmented the SAX data to establish ground truth segmentations, which were considered core laboratory data. Three cardiovascular imaging physicians (S.G., D.S., and R.H.R.), with 6, 8, and 14 years of experience, respectively, reviewed and adjusted segmentations in 150 cases. Endocardial and epicardial contours at end systole and end diastole were manually traced (Circle cvi42, version 5.14.2; Circle Cardiovascular Imaging) with trabeculae and papillary muscles included in the blood pool and underdeveloped left or right secondary ventricles contoured. For training of DL networks, traced contours were converted into separate binary masks for the blood pool (combined if two ventricles were present) and myocardium.

## One stage: why it is needed, training data, architecture, loss

**Why:** The stage opens with the reason it exists (with a citation) and how the problem was framed. Then,
in a fixed order: training targets, training images and pre-processing (padding, resizing), the
architecture named with a one-clause description and citation, the loss, and hyperparameters sent to
Supporting Information. Short, and the same order for every stage.

**Do differently now:** British spelling (centres, localisation). "Supporting Information Table S3" for
"Appendix S3".

> Cropping the heart is necessary for a robust pipeline performance, as it centers the heart regardless of its size or position in the original image (18). Cropping the region of interest around the heart was reframed as a simplified segmentation problem. The model was trained to predict ground truth binary whole-heart masks on the basis of the manually segmented epicardial border. The model was trained using the segmented end-diastolic frames of all slices in the SAX stacks of the 175 training examinations. Nonsquare images were zero-padded to the largest side, and all images were resized to 256 × 256 pixels.
>
> This model was based on a modified U-Net 3+ architecture, an improvement on the conventional U-Net model that utilizes full-scale skip connections and can use deep supervision (19). The U-Net 3+ was trained using intersection over union loss with deep supervision (the model parameters were determined by Hyperband optimization; see Appendix S3 for full details).

## Inference, post-processing and derived clinical values

**Why:** What happens at inference, step by step: post-processing with its rule, the decision logic with
its reason in a parenthesis ("to lessen any effect of poor segmentation at the base or apex"), and each
clinical quantity defined by formula in prose. A reader could reimplement it from this paragraph.

**Do differently now:** "End-diastolic volume (EDV)" defined at first use in the Methods, before the
formulas use it; minus sign as an en dash or `$-$` in LaTeX.

> At inference, all slices and frames of the SAX stack were segmented. Postprocessing included removing any component separate from the heart, where the heart is defined as the largest connected component in three dimensions. From these masks, ventricular volume-time curves were created by summing the labeled blood pool voxels (scaled by voxel volume) across all slices for all cardiac phases. End systole and diastole were identified as the phases with the smallest and largest volumes by using the volume-time curve, constrained to the middle five slices (to lessen any effect of poor segmentation at the base or apex). End-systolic volume (ESV) and end-diastolic volume (EDV) were then defined as the volume (assessed over all slices) at these time points. Stroke volume was EDV – ESV, and ejection fraction (EF) was stroke volume/EDV. Myocardial mass was the sum of the myocardial voxels (scaled by voxel volume and myocardial density) in the end-diastolic phase. All volumes and mass were indexed to body surface area (BSA).

## Testing: held-out test set and external evaluation

**Why:** Two levels of testing. First, the held-out test set against ground truth: overlap metric per
slice and phase, clinical quantities by Bland-Altman, and a clinically meaningful threshold (with its
source) assessed by sensitivity and specificity. Second, the whole pipeline on unseen examinations,
including unseen sites, rated on a scale whose every category is defined inline.

**Do differently now:** "Dice similarity coefficient (DSC)" or the paper's defined form, not "Dice score".
Lists as (i), (ii)…. Name the ICC form in the Statistics subsection.

> For testing (50 examinations), the DL-predicted and ground truth blood pool and myocardial masks were compared per slice by using Dice score at end diastole and end systole. DL-derived ESV, EDV, stroke volume, and EF were compared with the results from manual core laboratory segmentation by using Bland-Altman and correlation analysis. Additionally, we calculated the sensitivity and specificity of identifying a dilated ventricle (defined as BSA-indexed EDV ≥ 156 mL/BSA$^{1.3}$ [3]) by using DL volumes, with the volumes derived from manual segmentation serving as the ground truth.
>
> The performance of the whole pipeline was tested by processing 475 unseen examinations (not used for previous training or testing), including data from six sites not represented in the training data (site breakdown in Appendix S1). All end-diastolic and end-systolic segmentations were examined by the clinical researcher, and the pipeline results were rated as follows: (a) satisfactory segmentation (appropriate for use in a clinical context), (b) segmentation requiring minor adjustments (small adjustment required in one or two slices), (c) segmentation requiring major adjustment (significant failure in more than two slices), and (d) crop failure (part or all of the heart missing from cropped images).
