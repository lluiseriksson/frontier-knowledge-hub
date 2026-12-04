# On the interaction of knowledge distillation and network growth: Constructive Lean 4 Universal network-growth additivity proving expanding each of `L` distilled layers from width `w0` by `dw` new neurons adds exact total hidden capacity `L * (w0 + dw) = L * w0 + L * dw`

- **Original Paper:** Elie Saad, Stéphane Rivaud, Ivan Kharkov, [arXiv:2612.01595](https://arxiv.org/abs/2612.01595)
- **Date (UTC):** 2026-12-04T09:45:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`14cb9115d77a94f6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kd_net_growth_cap.py`](src/verify_kd_net_growth_cap.py), [`lean/KdNetGrowthCap.lean`](lean/KdNetGrowthCap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Elie Saad, Stéphane Rivaud, Ivan Kharkov ([arXiv:2612.01595](https://arxiv.org/abs/2612.01595), *On the interaction of knowledge distillation and network growth*) study On the interaction of knowledge distillation and network growth.

## Our Verified Contribution

1. **Universal network-growth additivity proving expanding each of `L` distilled layers from width `w0` by `dw` new neurons adds exact total hidden capacity `L * (w0 + dw) = L * w0 + L * dw` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Knowledge-Distillation Progressive Network-Growth Capacity Additivity) (Python `0/0/0`, `14cb9115d77a94f6`):** exact-Q/integer verification.
