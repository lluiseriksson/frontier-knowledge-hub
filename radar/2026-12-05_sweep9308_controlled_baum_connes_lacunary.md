# Sweep #9308 — Controlled Baum-Connes Transfer, Lacunary Hyperbolic Injectivity & Rapid Decay Pushdown (`arXiv:2611.36244`, Cycle #655)

- **Date:** 2026-12-05
- **Paper:** *Controlled analytic properties and the Baum--Connes conjecture*, `arXiv:2611.36244` (`Functional Analysis & Geometric Group Theory / Quantitative K-Theory`)
- **Contribution:** [#8974 — `contributions/2026-12-05_controlled_baum_connes_lacunary/NOTE.md`](../contributions/2026-12-05_controlled_baum_connes_lacunary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9338` | **Lemma ID:** `LEM-2026-12-05-333316014`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_controlled_baum_connes_lacunary.py`, `-W error`, 105 exact rational/integer scale checks, sha256 `ace5bd942def2e2d956f3be061c93db57360fef0a61e30fcc4d1dc105441e5d`) + Lean 4.36.0 (`ControlledBaumConnesLacunary.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ace5bd942def2e2d956f3be061c93db57360fef0a61e30fcc4d1dc105441e5d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Unconditional lacunary injectivity (`thm:intro-weak-equivalence`, `thm:intro-injectivity`): finite asymptotic dimension of hyperbolic approximants `G_m` gives uniform operator norm localisation, yielding an injective lift of `B x_r G` and proving Baum-Connes injectivity for every lacunary hyperbolic group with all separable `G-C^*`-coefficients.
Geometric Rips transport threshold (`fig:directions`): at the classifying scale `d_delta = 32 delta + 20`, classes and polynomial indices descend coherently across `Psi_{m*}` whenever `16 d_delta = 512 delta + 320 < R_m`.
Rapid-decay defect pushdown (`prop:rd-pushdown`, `eq:fir`): self-adjoint defects of quasi-projections and quasi-unitaries at propagation `t` and matrix size `N` double propagation to `2t` and satisfy `||pi(b)|| <= C e^{2s+1/2} ||b||` whenever `2t ceil(log(2eNt)) <= R_m` under fast-growing injectivity radii.
Expander Cayley embeddings (`sec:intro`): sparse graphical small cancellation subsequences with controlled overlap embed expanders isometrically (refuting coarse embeddability and Baum-Connes with coefficients) while still satisfying full ordinary reduced Baum-Connes.
