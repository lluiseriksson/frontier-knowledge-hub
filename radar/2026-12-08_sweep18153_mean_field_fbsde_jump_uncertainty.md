# Sweep #18153 — Minimax Saddle Collapse, Jump-Diffusion Riccati Telescoping & Lifted Lions Convexity (`arXiv:2612.07736`, Cycle #1481)

- **Date:** 2026-12-08
- **Paper:** *Maximum principle for mean-field forward-backward stochastic systems with jumps under model uncertainty*, `arXiv:2612.07736` (`math.PR`)
- **Contribution:** [#16981 — `contributions/2026-12-08_mean_field_fbsde_jump_uncertainty/NOTE.md`](../contributions/2026-12-08_mean_field_fbsde_jump_uncertainty/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18183` | **Lemma ID:** `LEM-2026-12-08-333316840`
- **Verification:** **CLEAN PASS** — exact Q minimax saddle collapse, Eq. (P-P) Riccati telescoping & Lions convexity verifier (SHA-256 `b78e0c3974e30c2ee574d762ccd5ac368c7e0c0d4d3e995eecfd20a2d90fb9e4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Robust LQ ambiguity family sup_{ell in [0,1]} (ell m_1 + (1-ell) m_2) = max(m_1, m_2) collapses to boundary {0,1} or interior equalization m_1^{ell*} = m_2^{ell*}.
- Coupled 2-regime jump-diffusion Riccati difference satisfies exact matrix telescoping eq:P-P with strict denominator positivity Pi_t >= delta > 0.
- Discrete lifted Lions measure convexity generates exact nonnegative Bregman squares matching Fubini backward-forward jump-adjoint duality.
