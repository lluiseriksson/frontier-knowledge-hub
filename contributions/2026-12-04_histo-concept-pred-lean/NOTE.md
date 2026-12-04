# Evaluating and Improving Concept Prediction Models for Histopathological Discovery: Constructive Lean 4 Universal concept-bottleneck evaluation conservation proving correctly predicted plus mispredicted morphological concepts (`nOk + nErr = nTot`) bounds verified concepts (`nOk <= nTot`) and fixes `nErr = nTot - nOk`

- **Original Paper:** Julius Hense, Daniel Coelho de Castro, Shruthi Bannur, Farnoush Rezaei Jafari, Daniel Shao, Eric Zimmermann, [arXiv:2612.02224](https://arxiv.org/abs/2612.02224)
- **Date (UTC):** 2026-12-04T09:44:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d89e179a7a7fe674`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_histo_concept_pred.py`](src/verify_histo_concept_pred.py), [`lean/HistoConceptPred.lean`](lean/HistoConceptPred.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Julius Hense, Daniel Coelho de Castro, Shruthi Bannur, Farnoush Rezaei Jafari, Daniel Shao, Eric Zimmermann ([arXiv:2612.02224](https://arxiv.org/abs/2612.02224), *Evaluating and Improving Concept Prediction Models for Histopathological Discovery*) study Evaluating and Improving Concept Prediction Models for Histopathological Discovery.

## Our Verified Contribution

1. **Universal concept-bottleneck evaluation conservation proving correctly predicted plus mispredicted morphological concepts (`nOk + nErr = nTot`) bounds verified concepts (`nOk <= nTot`) and fixes `nErr = nTot - nOk` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Histopathology Concept-Prediction Discovery-Accuracy Partition Law) (Python `0/0/0`, `d89e179a7a7fe674`):** exact-Q/integer verification.
