# Successive Removal of Soltes Vertices: Constructive Lean 4 Complete All-n Classification of Soltes Cycles (C_n iff n = 11) & K_n / Star Obstructions

- **Original Paper:** Andrey A. Dobrynin, [arXiv:2612.02655](https://arxiv.org/abs/2612.02655)
- **Date (UTC):** 2026-12-03T04:38:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5313da41830b828`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_soltes_vertices_wiener.py`](src/verify_soltes_vertices_wiener.py), [`lean/SoltesVerticesWiener.lean`](lean/SoltesVerticesWiener.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrey A. Dobrynin ([arXiv:2612.02655](https://arxiv.org/abs/2612.02655), *On the successive removal of Soltes vertices*) proves that for every positive integer `k`, there exists a connected graph `G` with `k` Soltes vertices that can be removed one by one in any order while preserving connectivity and keeping the Wiener index `W(G)` invariant at every step.

## Our Verified Contribution

1. **COMPLETE Constructive All-`n >= 3` Classification of Soltes Cycles (`C_n` iff `n = 11`) & `K_n`/Star Obstructions (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for ALL integers `k, n, m`: (a) **COMPLETE SOLTES CYCLE CLASSIFICATION**: (i) NO even cycle `C_{2k}` (`k >= 2`) is Soltes (`6*k^3 != (2k-1)*((2k-1)^2 - 1)`, reducing to `(k - 3)^2 = 7` having no integer root!); AND (ii) an odd cycle `C_{2k+1}` (`k >= 1`) satisfies `W(C_{2k+1}) = W(P_{2k})` **IF AND ONLY IF `k = 5`** (uniquely `C_{11}`, `W(C_{11}) = W(P_{10}) = 165`!); (b) no complete graph `K_n` (`n >= 2`) has a Soltes vertex (`2*W(K_n) - 2*W(K_{n-1}) = 2*(n - 1) > 0`); and (c) deleting any leaf of star `K_{1, m}` (`m >= 2`) strictly drops `W` by `2*m - 1 > 0`.
2. **Exact All-Pairs BFS Wiener Index Audit Across `C_n`, `P_n`, `K_n`, `K_{1,m}` (Python `0/0/0`):** Verifies exact BFS Wiener indices for `n = 3..25`, confirms `C_{11}` is the unique Soltes cycle (`W = 165`, all 11 vertices Soltes), and verifies strict drops on `K_n` and stars.
