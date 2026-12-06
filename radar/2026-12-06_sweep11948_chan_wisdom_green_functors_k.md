# Sweep #11948 — Algebraic K-Theory of Green Functors, K(F_2_under), and Isotropy Spectral Sequences (`arXiv:2508.14207`, Cycle #1061)

- **Date:** 2026-12-06
- **Paper:** *The algebraic K-theory of Green functors*, `arXiv:2508.14207` (`Algebraic K-Theory, Equivariant Stable Homotopy & Representation Theory`)
- **Contribution:** [#11217 — `contributions/2026-12-06_chan_wisdom_green_functors_k/NOTE.md`](../contributions/2026-12-06_chan_wisdom_green_functors_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11978` | **Lemma ID:** `LEM-2026-12-06-333316420`
- **Verification:** **CLEAN PASS** — 34 zero-float exact-Q/Z checks pass (SHA-256 `5d28d2730f0166e6488391b719af55f22eccc4f5f4114be62f847857cf5772e3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact Equivariant Coefficient K-Groups (Thms. introthm: F2 & introthm: K of constant Z): resolves modular non-Maschke Green functors using finite projective dimension and Webb's G-theory of Z[C_{p^n}].
- Isotropy Spectral Sequence & Green Meadows (Thms. introthm: G theory SS & letterthm:splitting): establishes E_{n+1} collapse, Burnside G-theory splitting, and K_0 freeness over C_{p^n}-Green meadows.
