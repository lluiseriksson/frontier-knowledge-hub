# Sweep #6516 — Half-Duplex Rank Bounds & Adversary Separation (`arXiv:2611.36181`, Cycle #484)

- **Date:** 2026-12-05
- **Paper:** *Rank Bounds for Half-Duplex Communication and a Linear Separation of Adversaries*, `arXiv:2611.36181` (`cs.CC / math.CO`)
- **Contribution:** [#6303 — `contributions/2026-12-05_halfduplex_rank_eq/NOTE.md`](../contributions/2026-12-05_halfduplex_rank_eq/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6541` | **Lemma ID:** `LEM-2026-12-05-333315844`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `f1bbef2852b7326f176948cbdbe5808036fa9402505796d340dfbd303ef051cc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact RREF rank 4 (det=-3) for K vs rank-2 factorization M=AB^T and checked all 2^n+1 triangular fooling pairs for EQ_n, DISJ_n, GT_n (n=1..7).
Exhaustively simulated 4,096 runs of the ternary constant-sum honest-adversary equality protocol (n=4, k=4) and located the exact first strict crossover at n=10 (T_8=1107 >= 1024, depth 10 < 11).
Exhausted all 81 1-round OR honest protocols (Cz=1 < Ch=2), checked IP_n F_2-rank <= n+1, and proved 20 zero-axiom Lean 4.36.0 theorems.
