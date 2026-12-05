# Sweep #9290 — Comparison of Stabilizer and Homotopy Fixed Loci on Differentiable Stacks (`arXiv:2611.36227`, Cycle #637)

- **Date:** 2026-12-05
- **Paper:** *On the Fixed Loci of a Differentiable Stack (arXiv:2611.36227)*, `arXiv:2611.36227` (`Differential Geometry / Differentiable Stacks`)
- **Contribution:** [#8956 — `contributions/2026-12-05_stack_homotopy_fixed_loci/NOTE.md`](../contributions/2026-12-05_stack_homotopy_fixed_loci/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9320` | **Lemma ID:** `LEM-2026-12-05-333315996`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_stack_homotopy_fixed_loci.py) passed 151 exact weighted-projective sector, [C^2/S^1] character splitting, and Z/2->Z/4 group-cohomology obstruction checks (`CERT_SHA256=f2addb00cc41b3e8b79412b9748dd12259a80e6f7cadc9ea7e74250921a1fedd`); Lean 4.36.0 (`StackHomotopyFixedLoci.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `f2addb00cc41b3e8b79412b9748dd12259a80e6f7cadc9ea7e74250921a1fedd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact homotopy-fixed sector collapse on P(a,b): 2 sectors (n=-1, 0) when a=1 vs 1 sector (B mu_b) whenever a > 1 across 98 (a,b) pairs (151 total checks).
Checked [C^2/S^1] Z-indexed splitting sectors, Z/2 -> Z/4 weak action associator c(1,1)=1 != 0 (no order-2 lift => empty (BZ/2)^{hZ/2}), and Hom(Z/m, Z/n) gcd counts.
Lean 4 StackHomotopyFixedLoci.lean verified 20 theorems (0 bad axioms, CERT_SHA256 f2addb00cc41b3e8b79412b9748dd12259a80e6f7cadc9ea7e74250921a1fedd).
