# Sweep #12413 — Hochschild (Co)Homology Spectral Sequences of Epsilon-Strongly Graded Algebras (`arXiv:2507.16778`, Cycle #1081)

- **Date:** 2026-12-06
- **Paper:** *Homology of epsilon-strongly graded algebras*, `arXiv:2507.16778` (`Noncommutative Algebra, Graded Rings & Hochschild Homology`)
- **Contribution:** [#11617 — `contributions/2026-12-06_jerez_epsilon_strongly_graded_homology/NOTE.md`](../contributions/2026-12-06_jerez_epsilon_strongly_graded_homology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12443` | **Lemma ID:** `LEM-2026-12-06-333316440`
- **Verification:** **CLEAN PASS** — 42 zero-float exact-Q/Z checks pass (SHA-256 `fc956d148d0f47ba330da4123f461bc86dc10215d33e50a4a15074c15ead043b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Unified Spectral Sequences (Thms. 1 & 2): generalizes Lorenz's spectral sequence from strongly graded algebras to epsilon-strongly graded algebras via partial representations.
- Conjugacy & Centralizer Splitting (Thms. 3 & 4): splits E^2 pages over Conj(G) and reduces calculations to centralizers C_g via the globalization functor.
