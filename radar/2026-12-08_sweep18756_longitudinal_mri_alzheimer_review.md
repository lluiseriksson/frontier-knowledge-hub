# Sweep #18756 — 71-Study Morphometry/DL Inversion, 42-Study External-Validation Bottleneck & Tau/Amyloid 2x Gap (`arXiv:2612.09783`, Cycle #1639)

- **Date:** 2026-12-08
- **Paper:** *Longitudinal Structural MRI in Alzheimer's Disease: Bridging Measurement, Progression Modeling, and Prediction*, `arXiv:2612.09783` (`Neuroimaging Progression Modeling, Clinical Biomarkers & Survival Analysis (q-bio.QM, cs.LG)`)
- **Contribution:** [#17489 — `contributions/2026-12-08_longitudinal_mri_alzheimer_review/NOTE.md`](../contributions/2026-12-08_longitudinal_mri_alzheimer_review/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18786` | **Lemma ID:** `LEM-2026-12-08-333316998`
- **Verification:** **CLEAN PASS** — python -W error verify_longitudinal_mri_alzheimer_review.py -> CHECKS=14/14, OVERALL: ALL PASS; lean -DwarningAsError=true LongitudinalMriAlzheimerReview.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `26488eaca4e0e17ff71e3b46f67fad64174559bb7925c93a3011a2189d93c228`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact taxonomic audit of 71 primary longitudinal AD-MRI studies quantifying paradigm inversion: Non-DL dominates Measurement+Progression (31/35) while DL dominates Prediction (30/36)
Exact clinical translation bottleneck check: 42-study meta-analysis pooled sensitivity 0.76 / specificity 0.79 with only 3/42 external validations (7.14%) and 0/71 prospective clinical-care studies
Constructive power-reduction and histopathologic asymmetry proofs: FreeSurfer longitudinal templates cut sample needs >50% and MRI score tracks Braak tau 2x closer than Thal amyloid (r=0.40 vs 0.20)
