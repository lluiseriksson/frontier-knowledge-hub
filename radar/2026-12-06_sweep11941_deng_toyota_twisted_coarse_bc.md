# Sweep #11941 — Twisted Coarse Baum-Connes with Stable Coarse Algebras for Relative Hyperbolic Groups (`arXiv:2509.06876`, Cycle #1054)

- **Date:** 2026-12-06
- **Paper:** *The twisted coarse Baum--Connes conjecture and relative hyperbolic groups*, `arXiv:2509.06876` (`Coarse Geometry, Operator Algebras & Higher Index Theory`)
- **Contribution:** [#11210 — `contributions/2026-12-06_deng_toyota_twisted_coarse_bc/NOTE.md`](../contributions/2026-12-06_deng_toyota_twisted_coarse_bc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11971` | **Lemma ID:** `LEM-2026-12-06-333316413`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_deng_toyota_twisted_coarse_bc.py`, `-W error`, 363 checks: partial-translation propagation triangle bounds, coarse equivalence scaling & N-nerve Mayer-Vietoris Euler balance) + Lean 4.36.0 (`DengToyotaTwistedCoarseBc.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a9eaa6f045d445a32007f2a688474d30b5056d5efe81beff3a1e21d65be78c70`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Stable Coarse Algebra Permanence (Thm. 1 & Subspace Thm.): stabilizes coarse coefficients under B(H) and matrix operations so twisted Roe K-theory inherits coarse equivalence invariance and subspace closure.
- Relative Hyperbolic Characterization (Thm. main): removes Fukaya-Oguni's finite classifying-space assumption via decomposition complexity, proving coarse BC for relative hyperbolic groups over extended peripherals.
