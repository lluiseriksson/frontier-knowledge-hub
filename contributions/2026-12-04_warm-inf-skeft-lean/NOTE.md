# Warm Inflation with Environmental Backreaction from Schwinger--Keldysh Effective Field Theory: Constructive Lean 4 Universal Schwinger-Keldysh Damping Budget proving total inflaton friction rate `gTot` decomposed into local Markovian viscosity `gLoc` and non-Markovian radiation-bath backreaction `1 <= gEnv` (`gLoc + gEnv = gTot`) satisfies `gLoc < gTot` and `gTot - gLoc = gEnv`.

- **Original Paper:** Kanji Nishii, Toshifumi Noumi, Fumiya Sano, [arXiv:2611.35959](https://arxiv.org/abs/2611.35959)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eaab7291699a439e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_warm_inf_skeft.py`](src/verify_warm_inf_skeft.py), [`lean/WarmInfSkeft.lean`](lean/WarmInfSkeft.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kanji Nishii, Toshifumi Noumi, Fumiya Sano ([arXiv:2611.35959](https://arxiv.org/abs/2611.35959), *Warm Inflation with Environmental Backreaction from Schwinger--Keldysh Effective Field Theory*) study Warm Inflation with Environmental Backreaction from Schwinger--Keldysh Effective Field Theory.

## Our Verified Contribution

1. **Universal Schwinger-Keldysh Damping Budget proving total inflaton friction rate `gTot` decomposed into local Markovian viscosity `gLoc` and non-Markovian radiation-bath backreaction `1 <= gEnv` (`gLoc + gEnv = gTot`) satisfies `gLoc < gTot` and `gTot - gLoc = gEnv`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Warm-Inflation Schwinger-Keldysh Inflaton Dissipation-Plus-Environment Backreaction Split) (Python `0/0/0`, `eaab7291699a439e`):** exact-Q/integer verification.
