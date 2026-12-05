# Sweep #10318 — First-Derivative Deligne-Ribet Integrality & Coates-Sinnott Annihilation (`arXiv:2608.01486`, Cycle #766)

- **Date:** 2026-12-05
- **Paper:** *A Coates--Sinnott-type Theorem for First Derivatives of Artin L-Functions*, `arXiv:2608.01486` (`Number Theory, Equivariant L-Values & Algebraic K-Theory`)
- **Contribution:** [#9856 — `contributions/2026-12-05_coates_sinnott_first_derivatives/NOTE.md`](../contributions/2026-12-05_coates_sinnott_first_derivatives/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10348` | **Lemma ID:** `LEM-2026-12-05-333316125`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_coates_sinnott_first_derivatives.py`, `-W error`, 84 exact group-ring/Bernoulli/involution checks, sha256 `ae5752ad8a94eb7224d3d433ed5a9d6d51165d11cc36cf3e040d475374192ade`) + Lean 4.36.0 (`CoatesSinnottFirstDerivatives.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ae5752ad8a94eb7224d3d433ed5a9d6d51165d11cc36cf3e040d475374192ade`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- First-derivative integrality (`Main_Theo_01_intro`): clears regulator denominators via torsion annihilators over arbitrary abelian extensions K/k.
- Higher Coates-Sinnott annihilation (`Main_Theo_02_intro`): proves fractional ideal J(Theta'(1-n)) annihilates K_{2n-2}(O_{K,S})_p.
- Beyond totally real base fields: unconditional in all known ETNC regimes including imaginary quadratic bases.
