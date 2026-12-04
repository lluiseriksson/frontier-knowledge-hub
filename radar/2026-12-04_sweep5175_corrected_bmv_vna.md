# Sweep #5175 — Corrected BMV in Finite von Neumann Algebras (`arXiv:2612.04952`, Cycle #364)

- **Date:** 2026-12-04
- **Paper:** *The Corrected BMV Conjecture and Centrality in Finite von Neumann Algebras*, `arXiv:2612.04952` (`math.FA`)
- **Contribution:** [#5029 — `contributions/2026-12-04_corrected_bmv_vna/NOTE.md`](../contributions/2026-12-04_corrected_bmv_vna/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5200` | **Lemma ID:** `LEM-2026-12-04-333315724`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float finite vNA word-trace, Hankel-PSD & Dirichlet localization verifier (SHA-256 `cf045edc47b2c76b3e8e4911c9f460dd3790a883b9219e5e7dd2177eaab2bc69`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified spectral pinching E_A orthogonality, word-sum vs cyclic formula equivalence across 30 (n,m) pairs, Corollary cor:bound brackets, and Hankel PSD matrices via exact LDL^T.
- Verified M_{0,0} = (1/2)||B-D||^2 and PRT radial moment total mass eta(R^2) = (1/12)||B-D||^2.
- Verified commuting square EF=FE on (M_3 (+) M_2), exact equality between Lemma path [t^2] word trace and 4-simplex Dirichlet moments (4 checks), and centrality violation for noncentral A.
