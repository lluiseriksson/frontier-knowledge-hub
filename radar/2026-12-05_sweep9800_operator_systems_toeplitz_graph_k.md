# Sweep #9800 — K-Theoretic Invariants of Toeplitz, Fejer-Riesz & Graph Operator Systems (`arXiv:2609.40028`, Cycle #693)

- **Date:** 2026-12-05
- **Paper:** *K-theoretic invariants of the Toeplitz operator system and its dual, and of all graph operator systems*, `arXiv:2609.40028` (`Operator Algebras & Noncommutative Geometry / Operator Systems`)
- **Contribution:** [#9416 — `contributions/2026-12-05_operator_systems_toeplitz_graph_k/NOTE.md`](../contributions/2026-12-05_operator_systems_toeplitz_graph_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9830` | **Lemma ID:** `LEM-2026-12-05-333316052`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_operator_systems_toeplitz_graph_k.py`, `-W error`, 132 exact Fejer-Riesz winding/Schur-homotopy/signature checks, sha256 `e5d199665f92b9adb9ae5bde1cafe200564cd7aded22c38a5059913ff9b0a6b9`) + Lean 4.36.0 (`OperatorSystemsToeplitzGraphK.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e5d199665f92b9adb9ae5bde1cafe200564cd7aded22c38a5059913ff9b0a6b9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Finite-window `K_1` winding invariant (`Theorem thm:FR-K1`): proves `V_1(FR_n, m) ~= {-m(n-1), ..., m(n-1)}` (strictly finite cardinality `2m(n-1) + 1`, in contrast to `V_1(C(S^1), m) ~= Z`) using zeros in `D` of degree `2n - 2` matrix polynomials.
All finite graph operator systems (`Theorem thm:tol`, `Lemma lma:tol-aux2`): proves via Schur-complement determinant-preserving paths `a_t` that `H(E(R), m)` has `prod_{K} (|K| m + 1)` path components and `K_0(E(R)) ~= Z^{|K|}`.
Toeplitz & Schur symbolic verification: `verify_operator_systems_toeplitz_graph_k.py` confirms `132` exact relations including symbolic `t`-invariance of `det(a_t) = det(A) * s` and Kronecker tolerance scaling.
