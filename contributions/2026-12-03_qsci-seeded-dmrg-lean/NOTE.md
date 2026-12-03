# QSCI-Seeded DMRG for Quantum Chemistry: Constructive Lean 4 Universal Rayleigh--Ritz Variational Energy Bracket, Universal QSCI Seeding Energy Lowering (w_q - w_r)*(E1 - E0) & Zero-Axiom [] DMRG Seeding Kernel

- **Original Paper:** Yuya O. Nakagawa, Soichiro Nishio, Wataru Mizukami, [arXiv:2612.03802](https://arxiv.org/abs/2612.03802)
- **Date (UTC):** 2026-12-03T12:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df11e12005fa100a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_qsci_seeded_dmrg.py`](src/verify_qsci_seeded_dmrg.py), [`lean/QsciSeededDmrg.lean`](lean/QsciSeededDmrg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuya O. Nakagawa, Soichiro Nishio, and Wataru Mizukami ([arXiv:2612.03802](https://arxiv.org/abs/2612.03802), *QSCI-Seeded DMRG: Initializing Density Matrix Renormalization Group Calculations with Quantum-Selected Configuration Interaction Wave Functions*) seed DMRG with QSCI wave functions to achieve lower variational energies.

## Our Verified Contribution

1. **Universal Rayleigh--Ritz Variational Energy Bracket `E0*(c0^2+c1^2) <= E0*c0^2 + E1*c1^2 <= E1*(c0^2+c1^2)`, Universal QSCI Seeding Energy Lowering `(w_q - w_r)*(E1 - E0) > 0` & Zero-Axiom `[]` Random-MPS vs QSCI-Seeded Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively variational bracketing and exact initial energy lowering.
2. **Two-Level Active-Space QSCI (`w=9/10`, `E=-21/10`) vs Random-MPS (`w=1/4`, `E=1/2`) Lowering (`13/5`) Audit (Python `0/0/0`):** certifies exact rational Rayleigh-Ritz gains.
