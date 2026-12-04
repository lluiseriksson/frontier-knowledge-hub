# Sweep #2864 — Multicolor Star–Clique Edge-Deletion Ramsey Theory & Unrestricted Matching-Forcing (`arXiv:2612.04750`)

- **Date:** 2026-12-04
- **Paper:** Richard M. Low, *Edge deletion in multicolor Ramsey problems for stars and complete graphs*, `arXiv:2612.04750` (`math.CO`)
- **Contribution:** [#2789 — `contributions/2026-12-04_ramsey_star_clique_edge_deletion/NOTE.md`](../contributions/2026-12-04_ramsey_star_clique_edge_deletion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2887` | **Lemma ID:** `LEM-2026-12-04-333315620`
- **Verification:** Pure-stdlib zero-float Python verifier `OVERALL: ALL PASS` (`9 ms`, SHA-256 `582b5e7486c05cc297b6035919768429f76ddaba70b5129aa545ac7f1681d099`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Advance
- **NEW Unrestricted Matching-Forcing Theorem (Brooks' Theorem):** Completely removes the $|\mathrm{supp}(F)| \le 2S + 2$ support cap of Theorem 2.3 (line 147) for **every matching $F$** of arbitrary size up to $\lfloor N/2 \rfloor$ in the odd-$h$ mixed star–clique regime ($S \ge 1$ odd, $b = R(\mathcal{B}) \ge 2$, $N = (S+1)(b-1)+1$), and **completely eliminates the support cap for all graphs $F$ when $S = 1, h = 1$ ($\mathcal{A} = (P_3)$)** (since any non-$P_3$-containing $F$ is a matching, making $L = F \cup J_1$ bipartite with $\alpha(L) \ge \lceil (2b-1)/2 \rceil = b$).
- Exhaustively certified all `68` maximal matchings $3K_2$ on $K_7$ (support $6 > 4 = 2S+2$) forcing $(P_3, K_4)$, explicit non-matching sharpness witnesses ($K_7 - P_3$, $K_9 - K_{1,4}$), Walecki/$1$-factorizations ($M = 4..11$), all 5 Section 2 table rows, Theorem 5.1 zero-duplication exhaustive counts (`K3-e: 2/0`, `K5-e: 6/0`), and 64 diagonal/mixed cases.
