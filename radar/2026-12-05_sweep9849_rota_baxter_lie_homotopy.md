# Sweep #9849 — Minimal Model & Simultaneous L_infty Deformation Complex of Rota-Baxter Lie Algebras (`arXiv:2608.17790`, Cycle #742)

- **Date:** 2026-12-05
- **Paper:** *Deformations and homotopy theory of Rota-Baxter Lie algebras*, `arXiv:2608.17790` (`Operads, Homotopy Algebras & Rota-Baxter Lie Deformation Theory`)
- **Contribution:** [#9465 — `contributions/2026-12-05_rota_baxter_lie_homotopy/NOTE.md`](../contributions/2026-12-05_rota_baxter_lie_homotopy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9879` | **Lemma ID:** `LEM-2026-12-05-333316101`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_rota_baxter_lie_homotopy.py`, `-W error`, 693 exact shuffle/weight-lambda-RB/descendent-Jacobi/cone checks, sha256 `c90c3cae65ef4e2a83be45bf6cd735e4814fca7a2cce08c1c5b67b641c4fa6f8`) + Lean 4.36.0 (`RotaBaxterLieHomotopy.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `c90c3cae65ef4e2a83be45bf6cd735e4814fca7a2cce08c1c5b67b641c4fa6f8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Minimal model via Morse matching (`Theorem Thm: Minimal model`): constructs the symmetric homotopy cooperad S(RBL_lambda^!) and proves Omega(RBL_lambda^!) resolves RBL_lambda cleanly.
- Simultaneous deformation L_infty (`Theorems Thm: rb-L-infty`, `prop: cochain complex of RBLA`): realizes simultaneous bracket + operator deformations as Maurer-Cartan elements in the shifted mapping cone.
- Associative-to-Lie comparison (`Proposition prop: comparison morphism`): connects (RBL_lambda)_infty to the Rota-Baxter associative minimal model (RB_lambda)_infty via antisymmetrization.
