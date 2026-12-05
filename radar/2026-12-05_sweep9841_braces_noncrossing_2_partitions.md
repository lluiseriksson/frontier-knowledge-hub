# Sweep #9841 — Brace Operad Structure on Noncrossing 2-Partition Cohomology (`arXiv:2608.24820`, Cycle #734)

- **Date:** 2026-12-05
- **Paper:** *Braces on the cohomology of noncrossing 2-partitions*, `arXiv:2608.24820` (`Operadic Algebraic Combinatorics & Poset Cohomology`)
- **Contribution:** [#9457 — `contributions/2026-12-05_braces_noncrossing_2_partitions/NOTE.md`](../contributions/2026-12-05_braces_noncrossing_2_partitions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9871` | **Lemma ID:** `LEM-2026-12-05-333316093`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_braces_noncrossing_2_partitions.py`, `-W error`, 96 exact Pi_2/planar-tree/Catalan/Brace-arity checks, sha256 `3aa3832525ddb4c83a2f9178178677191395fa62f7ab8050651603cf16123105`) + Lean 4.36.0 (`BracesNoncrossing2Partitions.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `3aa3832525ddb4c83a2f9178178677191395fa62f7ab8050651603cf16123105`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Explicit planar-tree isomorphism: quadratic rewriting R on incidence path algebra A^{n-1} reduces dim 18 -> 12 for n = 3 and identifies normal forms with tree-like chains.
- Combinatorial census: verifies |NC(n)| = C_n, |Pi_2(n)| = (n+1)^{n-1}, and dim h^{n-1}(Pi_2(n)) = |PT(n)| = (2n-2)! / (n-1)!.
- Operadic isomorphism (`Main Theorem`): matches partial composition o_* across partition fibers Pi_2(A u {*}) and Pi_2(B) with Brace grafting on planar rooted trees.
