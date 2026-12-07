# Sweep #17659 — Exponential Lower Bounds for Non-Commutative Circuits (`arXiv:2612.06725`, Cycle #1432)

- **Date:** 2026-12-07
- **Paper:** *Exponential Lower Bounds for Non-Commutative Circuits*, `arXiv:2612.06725` (`cs.CC`)
- **Contribution:** [#16512 — `contributions/2026-12-07_noncommutative_circuit_exp_lower_bound/NOTE.md`](../contributions/2026-12-07_noncommutative_circuit_exp_lower_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17689` | **Lemma ID:** `LEM-2026-12-07-333316791`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact interval gate-expansion & balanced-cut tensor verifier (SHA-256 `29675db660bac942f0d4d099378a58cf8729d08500d46a773af46d2d80259a1f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Converted any s-size non-commutative circuit for an ordered polynomial into an ordered circuit of size O(n^3 s) via n(n+1)/2+1 interval subcircuits.
Proved Structural Theorem: an s-gate ordered circuit (n >= 3) yields s rank-1 tensor terms sum f_i otimes g_i along balanced cuts n/3 <= |J_i| < 2n/3.
Established 2^Omega(n) non-commutative circuit lower bounds over every field for an explicit n-variate degree-n polynomial, permanent, determinant, and free ring circuits.
