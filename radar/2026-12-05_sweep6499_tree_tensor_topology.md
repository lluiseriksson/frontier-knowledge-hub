# Sweep #6499 — Learning Tree Tensor Network Topology with Optimal Copy Complexity (`arXiv:2611.38807`, Cycle #467)

- **Date:** 2026-12-05
- **Paper:** *Learning the topology of tree tensor networks with optimal copy complexity*, `arXiv:2611.38807` (`quant-ph / cs.LG / math.CO`)
- **Contribution:** [#6286 — `contributions/2026-12-05_tree_tensor_topology/NOTE.md`](../contributions/2026-12-05_tree_tensor_topology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6524` | **Lemma ID:** `LEM-2026-12-05-333315827`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `2280d41cd7f65b2ac921849940ae212ab10cd1ac1dc810681c0b55d55a8221e9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Simulated Algorithm 1 GOSGS(s) cleanly across n=8 binary (5 tests), n=9 two-hub (s=2 hull contraction 36 tests vs s=3 exact 62 tests), and k0=2 coarsening (s=2 star vs s=4 T^{(2)}), plus 35 N_T(s) checks.
Verified 20 quartet reduced spectra (q in {2,3,4}, chi in [q, q^2-1]) sum to 1 with exact chi-tail = theta*eps and proved eps_{2,3} = 1/36 in pure rational arithmetic.
Confirmed orthogonality, X^4 & Z^{-1}Z^{-1}ZZ stabilizer invariance, and exact Schmidt rank=d across all 14 nontrivial bipartitions of [[4,2,2]]_d (d=2,3) alongside 20 zero-axiom Lean 4.36.0 theorems.
