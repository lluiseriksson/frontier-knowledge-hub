# Sweep #14802 — De Bruyn-Goryainov-Xie-Yan-Zullo (arXiv:2611.25727): Fourier Bases of Square-Order Paley Graphs (`arXiv:2611.25727`, Cycle #1245)

- **Date:** 2026-12-07
- **Paper:** *Fourier Bases from Optimal Eigenfunctions of Paley Graphs of Square Order*, `arXiv:2611.25727` (`math.CO`)
- **Contribution:** [#13839 — `contributions/2026-12-07_debruyn_goryainov_xie_yan_zullo_paley_fourier_basis/NOTE.md`](../contributions/2026-12-07_debruyn_goryainov_xie_yan_zullo_paley_fourier_basis/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14832` | **Lemma ID:** `LEM-2026-12-07-333316604`
- **Verification:** **CLEAN PASS** — verify_debruyn_goryainov_xie_yan_zullo_paley_fourier_basis.py PASS 184/184 + DeBruynGoryainovPaleyFourier.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `d71e10f497dc00511858fb358698e5f629e417935d206a94e094e73e9e0e7ce6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact P(q^2) eigenfunction equations over F_9, F_25, F_49, and F_81 confirming minimum support q+1 and eigenvalues s=-(q+1)/2 (q=1 mod 4) vs r=(q-1)/2 (q=3 mod 4).
Certified exact full rank (q^2-1)/2 per eigenspace, full rank q^2-1 on punctured field F_{q^2}^x, and Corollary co:main parity constraints (P1)-(P3).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems for eigenspace dimension partition, eigenvalue sum -1 and difference q, norm-one index split, and (q^2+1)/2 constraint parity.
