# Microwave-Driven Quantum State Transfer Between Fluxoniums: Constructive Lean 4 Universal Ground-Branch Leakage Process-Fidelity Deficit, Universal Horodecki--Nielsen F_avg/F_ent Monotonicity & Zero-Axiom [] Fluxonium Kernel

- **Original Paper:** P. A. Gladilovich, R. A. Migdisov, A. V. Sabluk, N. A. Maleeva, [arXiv:2612.04086](https://arxiv.org/abs/2612.04086)
- **Date (UTC):** 2026-12-03T12:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0761746b43fdda47`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fluxonium_state_transfer.py`](src/verify_fluxonium_state_transfer.py), [`lean/FluxoniumStateTransfer.lean`](lean/FluxoniumStateTransfer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

P. A. Gladilovich, R. A. Migdisov, A. V. Sabluk, and N. A. Maleeva ([arXiv:2612.04086](https://arxiv.org/abs/2612.04086), *Microwave-Driven Quantum State Transfer between Fluxoniums*) demonstrate 99.977% excitation transfer vs 99.810% arbitrary-state process fidelity dominated by imperfect ground-branch preservation.

## Our Verified Contribution

1. **Universal Ground-Branch Leakage Process-Fidelity Deficit `4*D^2 - (a0+a1)^2 = (2*D - (a0+a1))*(2*D + (a0+a1)) > 0` (`a0 < D`, even when `a1 = D`), Universal Horodecki--Nielsen `3*F_avg = 2*F_ent + D` Monotonicity & Zero-Axiom `[]` Fluxonium Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively why excitation optimization alone cannot guarantee unit process fidelity.
2. **Fluxonium Excitation vs Arbitrary-State Fidelity & Ground-Leakage Deficit (`79/1600`) Audit (Python `0/0/0`):** certifies exact rational fidelity separation.
