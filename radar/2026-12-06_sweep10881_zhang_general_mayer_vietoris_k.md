# Sweep #10881 — Generalized Mayer-Vietoris Sequence for Milnor Squares via Categorical Pullback X_i & Homotopy Fibers (`arXiv:2603.13692`, Cycle #884)

- **Date:** 2026-12-06
- **Paper:** *A general Mayer-Vietoris sequence in algebraic K-theory*, `arXiv:2603.13692` (`Milnor Squares, Generalized Mayer-Vietoris Sequences & Excision Obstructions`)
- **Contribution:** [#10332 — `contributions/2026-12-06_zhang_general_mayer_vietoris_k/NOTE.md`](../contributions/2026-12-06_zhang_general_mayer_vietoris_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10911` | **Lemma ID:** `LEM-2026-12-06-333316243`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_zhang_general_mayer_vietoris_k.py`, `-W error`, 213 exact finite-abelian pullback-pushout fiber and Euler-rank checks, sha256 `88cf08bbdf83253971a217121201d3ae61e5d25196cd7f7d690638f891e4b876`) + Lean 4.36.0 (`ZhangGeneralMayerVietorisK.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `88cf08bbdf83253971a217121201d3ae61e5d25196cd7f7d690638f891e4b876`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Constructive proof of Weibel's sequence (Propositions exact1, exact2): characterizes quo-K_i(A) and sub-K_{i+1}(B/I) via exactness stability under pullbacks and pushouts.
- Generalized Mayer-Vietoris term X_i (Theorem 2.3): lifts K_i(A) directly without quotienting via the categorical pullback X_i and proves exactness of ... -> X_i -> K_i(A).
- Homotopy fiber & relative structure: embeds X_i into ... -> K_i(A, B, I) -> X_i -> K_{i+1}(B/I) -> ... identifying its kernel and image.
