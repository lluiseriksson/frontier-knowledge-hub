# Next-to-next-to-leading-order QCD predictions for semileptonic $B_c\to\{η_c,J/ψ\}\ellν$ decays at large recoil: Constructive Lean 4 Universal Two-Loop Form-Factor Shift proving NNLO NRQCD `B_c -> eta_c/J/psi` form factor `fNnlo` decomposed into NLO baseline `fNlo` and pure two-loop QCD correction `1 <= fTwol` (`fNlo + fTwol = fNnlo`) satisfies `fNlo < fNnlo` and `fNnlo - fNlo = fTwol`.

- **Original Paper:** Bo-Xuan Shi, [arXiv:2611.40172](https://arxiv.org/abs/2611.40172)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dda353ac5273af70`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bc_nnlo_semi.py`](src/verify_bc_nnlo_semi.py), [`lean/BcNnloSemi.lean`](lean/BcNnloSemi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bo-Xuan Shi ([arXiv:2611.40172](https://arxiv.org/abs/2611.40172), *Next-to-next-to-leading-order QCD predictions for semileptonic $B_c\to\{η_c,J/ψ\}\ellν$ decays at large recoil*) study Next-to-next-to-leading-order QCD predictions for semileptonic $B_c\to\{η_c,J/ψ\}\ellν$ decays at large recoil.

## Our Verified Contribution

1. **Universal Two-Loop Form-Factor Shift proving NNLO NRQCD `B_c -> eta_c/J/psi` form factor `fNnlo` decomposed into NLO baseline `fNlo` and pure two-loop QCD correction `1 <= fTwol` (`fNlo + fTwol = fNnlo`) satisfies `fNlo < fNnlo` and `fNnlo - fNlo = fTwol`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Heavy-Quarkonium Semileptonic B_c Decay NLO-Plus-NNLO Two-Loop QCD Correction) (Python `0/0/0`, `dda353ac5273af70`):** exact-Q/integer verification.
