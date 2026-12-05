# RPM-GPT: Learning explicit rock-physics models from elastic observations: Constructive Lean 4 Universal P-Wave vs S-Wave Modulus Inequality proving positive bulk modulus `1 <= kBulk` and shear modulus `1 <= gShear` guarantee scaled P-wave modulus `3 * kBulk + 4 * gShear` strictly dominates `3 * gShear` (`3 * gShear < 3 * kBulk + 4 * gShear`, i.e., `Vp^2 > Vs^2`) with exact gap `3 * kBulk + gShear`.

- **Original Paper:** Fansheng Xiong, Jiawei Liu, [arXiv:2612.05964](https://arxiv.org/abs/2612.05964)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a7d0beeed690b277`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rpmgpt_rock_el.py`](src/verify_rpmgpt_rock_el.py), [`lean/RpmgptRockEl.lean`](lean/RpmgptRockEl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fansheng Xiong, Jiawei Liu ([arXiv:2612.05964](https://arxiv.org/abs/2612.05964), *RPM-GPT: Learning explicit rock-physics models from elastic observations*) study RPM-GPT: Learning explicit rock-physics models from elastic observations.

## Our Verified Contribution

1. **Universal P-Wave vs S-Wave Modulus Inequality proving positive bulk modulus `1 <= kBulk` and shear modulus `1 <= gShear` guarantee scaled P-wave modulus `3 * kBulk + 4 * gShear` strictly dominates `3 * gShear` (`3 * gShear < 3 * kBulk + 4 * gShear`, i.e., `Vp^2 > Vs^2`) with exact gap `3 * kBulk + gShear`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Isotropic Elastic Rock-Physics P-Wave Modulus Dominance) (Python `0/0/0`, `a7d0beeed690b277`):** exact-Q/integer verification.
