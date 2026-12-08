# Cycle #2126 — Dark Matter Isopartner Electric & Dark Charge Quantization (`arXiv:2612.11475`)

- **Paper:** Chems eddine Merabet, Nabil Baouche, Amine Ahriche, Phung Van Dong, Nguyen Huy Thao, Van Que Tran, *Dark matter as an isopartner of normal matter*, [`arXiv:2612.11475`](https://arxiv.org/abs/2612.11475) (`hep-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_isopartner_hypercharge_quantization.py`](./verify_isopartner_hypercharge_quantization.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/IsopartnerHyperchargeQuantization.lean`](./lean/IsopartnerHyperchargeQuantization.lean)

## Verified Core Results
1. **Generalized Gell-Mann–Nishijima Electric & Dark Charges (`lrv_prd.tex`):** Exact rational checks on $Q = T_{3L} + T_{3H} + X$ and $D = T_{3H} + M$ across Standard Model doublets and dark isopartner representations.
2. **Dark Charge Difference Conservation:** Exact checks confirming $Q - D = T_{3L} + X - M$ invariance and electromagnetic neutrality $Q = 0$ on dark matter multiplet states.
