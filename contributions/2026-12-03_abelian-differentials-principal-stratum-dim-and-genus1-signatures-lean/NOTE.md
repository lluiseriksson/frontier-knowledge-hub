# Non-Asphericity of Strata of Abelian Differentials: Constructive Lean 4 Principal-Stratum Maximality (dim PH <= 4g-4) & Genus-One Signature Lower Bound (s >= 5)

- **Original Paper:** Dawei Chen, Jingyin Huang & Yu Qiu, [arXiv:2612.02401](https://arxiv.org/abs/2612.02401)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6aa78dc2371009ae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_abelian_strata_signatures.py`](src/verify_abelian_strata_signatures.py), [`lean/AbelianStrataSignatures.lean`](lean/AbelianStrataSignatures.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dawei Chen, Jingyin Huang, and Yu Qiu ([arXiv:2612.02401](https://arxiv.org/abs/2612.02401), *Non-asphericity of strata of Abelian differentials: fundamental groups and Smith theory*) prove that the principal stratum `PH_g(1^{2g-2})` is not an orbifold `K(π, 1)` for all `g >= 3` (`thm:intro-principal`) and establish a genus-one `k`-differential criterion (`thm:intro-numeric`) for nonzero signatures `μ` with `sum w_i = 0`, `gcd = 1`, and `max(#pos, #neg) >= 4`.

## Our Verified Contribution

1. **Principal-Stratum Dimension Maximality & Genus-One Signature Bounds (Lean 4 `2/2`, `0 Classical.choice`):** Proves constructively: (a) for EVERY genus `g >= 2` and EVERY positive zero-order partition `κ` of `2g - 2`, `dim PH(κ) = 2g + len(κ) - 2 <= 4g - 4`, with exact maximum `4g - 4` achieved by the principal stratum `1^{2g-2}`; AND (b) for EVERY balanced nonzero integer signature `μ` (`sum w_i = 0`, `w_i != 0`) satisfying `thm:intro-numeric` (`max(#pos, #neg) >= 4`), BOTH `#pos >= 1` and `#neg >= 1`, forcing exact minimum singularity count **`len(μ) >= 5`**, plus zero-sum conservation under singularity splitting!
2. **375-Case All-Partitions Strata (`g = 2..8`) & Genus-One Signature Audit (Python `0/0/0`):** Audits all `294` partitions across `g = 2..8` and `81` coprime balanced genus-one signatures.
