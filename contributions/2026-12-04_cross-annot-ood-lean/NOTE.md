# Cross-Annotation Bootstrapping for Weakly Supervised Oriented Object Detection: Constructive Lean 4 Universal Heterogeneous-Annotation Pool Conservation proving point-labeled `nPt`, horizontal-box `nHbb`, and oriented-box `nObb` annotations summing to `nTot` satisfy `nPt + nHbb <= nTot ∧ nTot - (nPt + nHbb) = nObb`

- **Original Paper:** Junyong Jang, Jeonggeun Kim, Hyun-Ho Kim, Sung-Ho Bae, Jaehyup Lee, [arXiv:2612.05327](https://arxiv.org/abs/2612.05327)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`27231b533d806252`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cross_annot_ood.py`](src/verify_cross_annot_ood.py), [`lean/CrossAnnotOod.lean`](lean/CrossAnnotOod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junyong Jang, Jeonggeun Kim, Hyun-Ho Kim, Sung-Ho Bae, Jaehyup Lee ([arXiv:2612.05327](https://arxiv.org/abs/2612.05327), *Cross-Annotation Bootstrapping for Weakly Supervised Oriented Object Detection*) study Cross-Annotation Bootstrapping for Weakly Supervised Oriented Object Detection.

## Our Verified Contribution

1. **Universal Heterogeneous-Annotation Pool Conservation proving point-labeled `nPt`, horizontal-box `nHbb`, and oriented-box `nObb` annotations summing to `nTot` satisfy `nPt + nHbb <= nTot ∧ nTot - (nPt + nHbb) = nObb` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cross-Annotation Bootstrapping Weakly-Supervised OOD Label-Pool Conservation) (Python `0/0/0`, `27231b533d806252`):** exact-Q/integer verification.
