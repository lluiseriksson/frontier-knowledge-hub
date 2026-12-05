# Sweep #9845 — Value-Exterior Splitting & Gersten Injectivity for Henselian Valued Fields (`arXiv:2608.18789`, Cycle #738)

- **Date:** 2026-12-05
- **Paper:** *Finite-coefficient K-theory of henselian valued fields and Gersten injectivity*, `arXiv:2608.18789` (`Algebraic K-Theory, Valued Fields & Gersten Injectivity`)
- **Contribution:** [#9461 — `contributions/2026-12-05_henselian_finite_k_gersten/NOTE.md`](../contributions/2026-12-05_henselian_finite_k_gersten/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9875` | **Lemma ID:** `LEM-2026-12-05-333316097`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_henselian_finite_k_gersten.py`, `-W error`, 413 exact value-exterior-splitting/Bouis-Kundu/Moore-CRT checks, sha256 `59d32f4027b900c0a3ebf07d9ad72685758393c15bedea3312e99265bcf030a5`) + Lean 4.36.0 (`HenselianFiniteKGersten.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `59d32f4027b900c0a3ebf07d9ad72685758393c15bedea3312e99265bcf030a5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Value-exterior splitting (`Theorem thm:intro-value-exterior-splitting`): identifies Fil_mot K(L; Z/N) as the exterior direct sum indexed by finite subsets of B with the J = empty specialization map.
- Prufer & regular henselian-pair Gersten injectivity (`Theorems thm:intro-prufer-ind-smooth-generic-injectivity`, `thm:intro-regular-henselian-pair-lifting`): proves K_n(R; Z/N) -> K_n(Frac(R); Z/N) injects cleanly.
- Arbitrary finite coefficients (`Remark rem:primary-decomposition-generic-injectivity`): splits S/N into primary Moore spectra to lift prime-power results to all invertible N.
