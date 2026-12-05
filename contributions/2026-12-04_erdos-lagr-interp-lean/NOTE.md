# Sharp Asymptotics for an Extremal Problem of Erdős on Lagrange Interpolation: Constructive Lean 4 Universal Extremal-Constant Sandwich proving lower, sharp, and upper Lebesgue-type bounds `lLo <= lAct <= lHi` preserve `lLo <= lHi` with exact interval split `(lAct - lLo) + (lHi - lAct) = lHi - lLo`

- **Original Paper:** Karam Gill, Bryan Bu, Hyunjun Yi, [arXiv:2612.04889](https://arxiv.org/abs/2612.04889)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`30fbfa8c07fc69be`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_erdos_lagr_interp.py`](src/verify_erdos_lagr_interp.py), [`lean/ErdosLagrInterp.lean`](lean/ErdosLagrInterp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Karam Gill, Bryan Bu, Hyunjun Yi ([arXiv:2612.04889](https://arxiv.org/abs/2612.04889), *Sharp Asymptotics for an Extremal Problem of Erdős on Lagrange Interpolation*) study Sharp Asymptotics for an Extremal Problem of Erdős on Lagrange Interpolation.

## Our Verified Contribution

1. **Universal Extremal-Constant Sandwich proving lower, sharp, and upper Lebesgue-type bounds `lLo <= lAct <= lHi` preserve `lLo <= lHi` with exact interval split `(lAct - lLo) + (lHi - lAct) = lHi - lLo` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Erdős Extremal Lagrange-Interpolation Asymptotic Sandwich) (Python `0/0/0`, `30fbfa8c07fc69be`):** exact-Q/integer verification.
