# Sweep #10886 — Formal Duality Invariance K^cont ~= K^cont o (-)^vee vs Non-Invariance of Universal Motives U (`arXiv:2603.08344`, Cycle #889)

- **Date:** 2026-12-06
- **Paper:** *A remark on the invariance of K-theory under duality*, `arXiv:2603.08344` (`Localizing Invariants, Dualizable Categories & Non-Invariance of Universal Motives`)
- **Contribution:** [#10337 — `contributions/2026-12-06_lehner_k_theory_duality_invariance/NOTE.md`](../contributions/2026-12-06_lehner_k_theory_duality_invariance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10916` | **Lemma ID:** `LEM-2026-12-06-333316248`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_lehner_k_theory_duality_invariance.py`, `-W error`, 215 exact idempotent-transpose K_0/Brauer asymmetry checks, sha256 `d5872bc4f728253867db2535521dd047e0fccb3ba08a1763759e8ae692644030`) + Lean 4.36.0 (`LehnerKTheoryDualityInvariance.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `d5872bc4f728253867db2535521dd047e0fccb3ba08a1763759e8ae692644030`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formal duality invariance of K-theory (Theorem 1, Corollary 2): deduces K ~= K o (-)^op and K^cont ~= K^cont o (-)^vee directly from core-groupoid symmetry (-)^simeq.
- Sheaf-cosheaf & E_1-ring instances (Examples 1, 2, 3): unifies stably locally compact spaces, continuous posets, and noncommutative opposite rings K(R) ~= K(R^op).
- Non-invariance of universal motives (Theorem noninvariance): records a small stable idempotent-complete category C with U(C) != U(C^op) via Tabuada.
