# Sweep #10345 — Categorical Conjugation, 2-Periodic Doubling and Exact 8-Periodic Octagons of Witt Groups (`arXiv:2607.06454`, Cycle #793)

- **Date:** 2026-12-05
- **Paper:** *Categories with conjugation and octagons of Witt groups*, `arXiv:2607.06454` (`Categories with Duality, Conjugation & Witt Group Octagons`)
- **Contribution:** [#9883 — `contributions/2026-12-05_lewis_tignol_witt_octagons/NOTE.md`](../contributions/2026-12-05_lewis_tignol_witt_octagons/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10375` | **Lemma ID:** `LEM-2026-12-05-333316152`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_lewis_tignol_witt_octagons.py`, `-W error`, 81 exact Z/8Z-octagon/2-doubling/Euler-rank checks, sha256 `03ed7ca14eafc8da92af4d8b6a1643d8809e81dae6d4c489d1fbaea414c85b22`) + Lean 4.36.0 (`LewisTignolWittOctagons.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `03ed7ca14eafc8da92af4d8b6a1643d8809e81dae6d4c489d1fbaea414c85b22`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Categorical 2-periodic doubling: proves iterating conjugation doubling (C, iota, lambda) -> (C', iota', lambda') gives (C, iota, lambda) ~= (C'', iota'', lambda'').
- 8-periodic duality octagon & hyperbolicity: proves two consecutive functors in the 8-cycle always carry symmetric spaces into hyperbolic spaces.
- Unifying exactness criteria: proves Witt octagon exactness for artinian abelian categories and split exact categories with semilocal rad-complete End(X), recovering Lewis, Grenier-Boley-Mahmoudi, and Warshauer.
