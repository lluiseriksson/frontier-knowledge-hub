# Sweep #17661 — Subexponential Directed Hamiltonicity (`arXiv:2612.06420`, Cycle #1434)

- **Date:** 2026-12-07
- **Paper:** *After ETH: Directed Hamiltonicity in Subexponential Time*, `arXiv:2612.06420` (`cs.DS`)
- **Contribution:** [#16514 — `contributions/2026-12-07_directed_hamiltonicity_subexponential/NOTE.md`](../contributions/2026-12-07_directed_hamiltonicity_subexponential/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17691` | **Lemma ID:** `LEM-2026-12-07-333316793`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact sparsification/CNF-width & Hamiltonian-reduction verifier (SHA-256 `06b1056e407468a17731dc7c1b7e784ecf3772c9554f8be1996cbb21210297be`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Solved Directed and Undirected Hamiltonian Cycle/Path in randomized 2^{O_delta(n/log^{1/2-delta} n)} time for every fixed delta in (0, 1/2).
Constructed deterministic sparsifier outputting n^O(r) spanning subgraphs H with Delta^+(H) <= 36 ceil(n/r)^2, giving Delta^+(H) <= 36(s+2)^4 at r=ceil(n/(s+2)^2).
Reduced bounded-outdegree Hamiltonicity to counting satisfying assignments mod p = O(log n) of bounded-width CNF (width <= 2 ceil(6/eps)) with survival probability >= (1-1/p)^n.
