# New MSW Invariants for Compact Calabi--Yau Threefolds (CYCLOPS): Constructive Lean 4 Universal Spectral-Flow Discriminant Invariance kappa*2q0' - q'^2 = kappa*2q0 - q^2, Universal DSZ Symplectic Pairing & Zero-Axiom [] Quintic Kernel

- **Original Paper:** Sergei Alexandrov, Soheyla Feyzbakhsh, Albrecht Klemm, Boris Pioline, Thorsten Schimannek et al., [arXiv:2612.02600](https://arxiv.org/abs/2612.02600)
- **Date (UTC):** 2026-12-03T13:00:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb8b69b34b0d5964`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_calabi_yau_msw_invariants.py`](src/verify_calabi_yau_msw_invariants.py), [`lean/CalabiYauMswInvariants.lean`](lean/CalabiYauMswInvariants.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sergei Alexandrov, Soheyla Feyzbakhsh, Albrecht Klemm, Boris Pioline, Thorsten Schimannek, et al. ([arXiv:2612.02600](https://arxiv.org/abs/2612.02600), *Pushing the boundaries: new MSW invariants for compact Calabi-Yau threefolds*) compute rank-0 Donaldson--Thomas (D4-D2-D0 / MSW) mock modular invariants via wall-crossing for one-parameter Calabi--Yau threefolds.

## Our Verified Contribution

1. **Universal MSW Spectral-Flow Invariance of the Reduced D0-Charge Discriminant (`kappa*(2*q0 + 2*k*q + k^2*kappa) - (q + k*kappa)^2 = kappa*2*q0 - q^2` for ALL `kappa, q, two_q0, k : Int`), Universal Dirac--Schwinger--Zwanziger Wall-Crossing Symplectic Pairing Antisymmetry & Additivity & Zero-Axiom `[]` Quintic (`kappa=5`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact spectral-flow symmetry underlying MSW mock modularity.
2. **Quintic CY3 (`kappa = 5`) 5-Shift Spectral-Flow Invariance (`q0_hat = 23/5`) & DSZ Symplectic Pairing (`29`) Audit (Python `0/0/0`):** certifies exact rational wall-crossing invariants.
