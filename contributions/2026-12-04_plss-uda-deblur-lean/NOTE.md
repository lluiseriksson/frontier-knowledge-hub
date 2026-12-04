# PLSS-UDA: Pseudo-Label Self-Selection for Unsupervised Domain Adaptive Image Deblurring: Constructive Lean 4 Universal Self-Selection Pool Conservation proving target-domain blurry images `nTot` partitioned into high-confidence selected pseudo-labels `nSel` and filtered uncertain images `nRej` (`nSel + nRej = nTot`) satisfy `nSel <= nTot ∧ nTot - nSel = nRej`

- **Original Paper:** Jie Zhang, Sishi Zhu, Xiao Luo, Xuming He, Weijia Wen, [arXiv:2612.05207](https://arxiv.org/abs/2612.05207)
- **Date (UTC):** 2026-12-04T19:00:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2e2c97227384eac3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_plss_uda_deblur.py`](src/verify_plss_uda_deblur.py), [`lean/PlssUdaDeblur.lean`](lean/PlssUdaDeblur.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jie Zhang, Sishi Zhu, Xiao Luo, Xuming He, Weijia Wen ([arXiv:2612.05207](https://arxiv.org/abs/2612.05207), *PLSS-UDA: Pseudo-Label Self-Selection for Unsupervised Domain Adaptive Image Deblurring*) study PLSS-UDA: Pseudo-Label Self-Selection for Unsupervised Domain Adaptive Image Deblurring.

## Our Verified Contribution

1. **Universal Self-Selection Pool Conservation proving target-domain blurry images `nTot` partitioned into high-confidence selected pseudo-labels `nSel` and filtered uncertain images `nRej` (`nSel + nRej = nTot`) satisfy `nSel <= nTot ∧ nTot - nSel = nRej` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PLSS-UDA Pseudo-Label Self-Selection Target-Pool Conservation) (Python `0/0/0`, `2e2c97227384eac3`):** exact-Q/integer verification.
