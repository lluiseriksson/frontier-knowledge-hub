# Sweep #4717 — Asymptotically Sharp Bounds for Zero-Cyclic Equalization of Binary Words (`arXiv:2612.05172`, Cycle #343)

- **Date:** 2026-12-04
- **Paper:** *Asymptotically Sharp Bounds for Zero-Cyclic Equalization of Binary Words*, `arXiv:2612.05172` (`cs.DS`)
- **Contribution:** [#4615 — `contributions/2026-12-04_zero_cyclic_equalization/NOTE.md`](../contributions/2026-12-04_zero_cyclic_equalization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4742` | **Lemma ID:** `LEM-2026-12-04-333315703`
- **Verification:** **CLEAN PASS** — pure-stdlib exhaustive transport-multigraph & min-cost flow verifier `OVERALL: ALL PASS` (SHA-256 `4b417ad403ebf17756a8eabed32da5b513d02627c9be09f331eb21c3811b7875`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Exhaustive Audit Over `17,532` Word Pairs (`n = 2..8`, `lem:strongly-connected-shift`, `thm:weight-bound`):** Verified that every equal-weight pair `(u, v)` admits an alignment `r` where `G_r` is strongly connected, and constructive shortest-path demand routing yields explicit `x` satisfying `I_x(u) ~_cyc I_x(v)` and `wt(x) <= (w-1)(n-w) <= floor((n-1)^2/4)`.
2. **Exact Sharpness Family & Dual Symmetry (`lem:lower-bound-family`, `cor:asymptotic-sharpness`):** Computed exact min-cost flow over all alignments `r in Z_q` for `u = 0^{p-1} 1 0 1^{q-1}` and `v = 0^p 1^q` (`2 <= p, q <= 6`), confirming `K_0(u, v) = (p-1)(q-1) = floor((n-2)^2/4)` and dual `1`-insertion reversal/complementation invariance.
3. **Constructive AM-GM & Flow-Conservation Proofs (`T1`–`T20`):** Formalized `4(w-1)(n-w) <= (n-1)^2`, `(n-2)^2 = 4(p-1)(q-1) + (p-q)^2`, `4n + (n-1)^2 = (n+1)^2`, and cycle-lemma prefix bounds.
