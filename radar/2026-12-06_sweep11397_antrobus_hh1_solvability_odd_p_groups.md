# Sweep #11397 — Graph Acyclicity Criterion for Solvability of HH^1(kP) in Odd Characteristic (`arXiv:2512.14555`, Cycle #955)

- **Date:** 2026-12-06
- **Paper:** *On solvability of HH^1 of odd p-groups*, `arXiv:2512.14555` (`Modular Representation Theory & Hochschild Cohomology`)
- **Contribution:** [#10735 — `contributions/2026-12-06_antrobus_hh1_solvability_odd_p_groups/NOTE.md`](../contributions/2026-12-06_antrobus_hh1_solvability_odd_p_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11427` | **Lemma ID:** `LEM-2026-12-06-333316314`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_antrobus_hh1_solvability_odd_p_groups.py`, `-W error`, 133 exact extraspecial p^{1+2}_+ group trace/centralizer, Witt Lie bracket Jacobi & DAG path checks, sha256 `ce2542f9dc269062919c2f78c5b93e8aa367a66f329ac4f05fc762e3964afb3b`) + Lean 4.36.0 (`AntrobusHh1SolvabilityOddPGroups.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ce2542f9dc269062919c2f78c5b93e8aa367a66f329ac4f05fc762e3964afb3b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Trace Graph Acyclicity Theorem (Theorem 1): HH^1(kP) is solvable as a Lie algebra iff the directed graph Gamma(P) built from tr^P_{C_P(x)}(y) outside Phi(C_P(x)/C_P(x)') has no directed cycles.
- Strong Solvability & Direct Products (Corollaries 1-2): bounds strong solvability degree by l(Gamma(P)) < n+1 and proves product compatibility at all odd primes (failing at p=2).
