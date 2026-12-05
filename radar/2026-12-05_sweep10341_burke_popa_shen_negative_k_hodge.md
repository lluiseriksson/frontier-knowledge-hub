# Sweep #10341 — Threefold Negative K-Theory, Q-Factoriality Defect and Mixed Hodge Weights (`arXiv:2607.12672`, Cycle #789)

- **Date:** 2026-12-05
- **Paper:** *Negative K-Theory and Hodge Theory*, `arXiv:2607.12672` (`Negative Algebraic K-Theory, Singularities & Mixed Hodge Theory`)
- **Contribution:** [#9879 — `contributions/2026-12-05_burke_popa_shen_negative_k_hodge/NOTE.md`](../contributions/2026-12-05_burke_popa_shen_negative_k_hodge/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10371` | **Lemma ID:** `LEM-2026-12-05-333316148`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_burke_popa_shen_negative_k_hodge.py`, `-W error`, 743 exact Weibel-cdh/Q-factoriality-defect/mixed-Hodge-weight checks, sha256 `b4ba0630cdc2109911f0321c9b070ce61391395a26371bdb7083cbe02b82eb5b`) + Lean 4.36.0 (`BurkePopaShenNegativeKHodge.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b4ba0630cdc2109911f0321c9b070ce61391395a26371bdb7083cbe02b82eb5b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Klt threefold negative K-theory: establishes K_{-3}(X)=0, resolution Picard cokernel formula for K_{-2}(X), and K_{-3}(X)_Q=K_{-2}(X)_Q=0 for rational singularities.
- Q-factoriality defect invariant: identifies K_{-1}(X)_Q with gr_2^W H^3(X,Q) and measures failure of global-vs-local analytic Q-factoriality.
- Mixed Hodge weight & m-rationality bridge: connects W_{j-i} H^j(X,Q) = 0 (j <= 2n - i) and Du Bois duality D_m to KH_{-i}(X)_Q = 0.
