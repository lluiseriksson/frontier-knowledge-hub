# Sweep #11913 — Vanishing of Chern Character Obstructions for Schatten-p Almost Representations (`arXiv:2509.25869`, Cycle #1026)

- **Date:** 2026-12-06
- **Paper:** *Vanishing of Topological Invariants For Unnormalized Schatten p multiplicative Maps*, `arXiv:2509.25869` (`Operator Algebras, Group Stability & Noncommutative Algebraic Topology`)
- **Contribution:** [#11182 — `contributions/2026-12-06_glebe_schatten_p_chern_vanishing/NOTE.md`](../contributions/2026-12-06_glebe_schatten_p_chern_vanishing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11943` | **Lemma ID:** `LEM-2026-12-06-333316385`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_glebe_schatten_p_chern_vanishing.py`, `-W error`, 72 checks: exact Schatten p vs dimension N*n^k scaling separation & unitary commutator trace moments) + Lean 4.36.0 (`GlebeSchattenPChernVanishing.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `7adfc28520b03d8d16f145597117ecf6c5ac74e01114e20e5dc017e643e0caa9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Vanishing of High Chern Characters (Thm. 1.1): shows ch_k(E_{rho_n}^Y) = 0 for all k >= p, demonstrating that higher even cohomology cannot obstruct Frobenius stability (p=2) or unnormalized Schatten p-stability via Dadarlat's invariant.
- Sharpness & Operator-Norm Growth Bounds: yields minimum matrix growth dimension m_n >> N n^k for asymptotic homomorphisms with defect o(1/n) carrying non-zero k-th Chern character.
