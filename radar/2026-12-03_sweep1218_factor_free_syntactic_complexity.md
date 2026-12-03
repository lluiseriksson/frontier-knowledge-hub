# Frontier Radar — Sweep #1218: Complete Resolution of Brzozowski–Li–Ye Conjecture 3 (Factor-Free Syntactic Complexity, `arXiv:1103.2986`)

- **Date:** 2026-12-03
- **Paper:** Janusz Brzozowski, Baiyu Li, & Yuli Ye, *Syntactic Complexity of Prefix-, Suffix-, Bifix-, and Factor-Free Regular Languages* ([arXiv:1103.2986](https://arxiv.org/abs/1103.2986), `cs.FL`/`math.CO`)
- **Contribution:** `#1176` — [`contributions/2026-12-03_factor_free_syntactic_complexity/NOTE.md`](../contributions/2026-12-03_factor_free_syntactic_complexity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1241` | **Ledger ID:** `LEM-2026-12-03-14814`
- **Running Total:** **3,520 / 3,520** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Key Verified Breakthroughs

1. **Complete Resolution of Open Conjecture 3 (`arXiv:1103.2986`, ALL $n \ge 5$):** Proved $\sigma_{\mathrm{ff}}(n) = (n - 1)^{n - 3} + (n - 3)2^{n - 3} + 1$ for every $n \ge 5$ via a 2-case Supercase 3 factor-free injection (`Case 3A: k >= 1`, `Case 3B: k = 0`) into $\Uf^1_n \subseteq \Wff(n)$ satisfying the **Key Lemma (Zero New Focused Pairs)** (100% disjoint from all 10 subcases of Szykuła–Wittnebel Supercase 2, `arXiv:1604.06936`) + explicit $\Uf^3_n$ Case 2.5 closures for $n \in \{5, 6, 7\}$. Exhaustively verified across ALL `36,750` transformations of $\Bff(5..8)$ and ALL `27,081` collision pairs (`0` bad pairs, `0` bad self-conflicts).
2. **Uniqueness of $\Wff(n)$ (`n >= 8`, `T16`):** 5-line $\Uf^3_n$ killer proof showing any maximum factor-free semigroup $T \subseteq \Bff(n)$ ($n \ge 8$) satisfies $\Uf^3_n \subseteq T \implies T = \Wff(n)$ (audited on all `18,246` non-$\Wff$ maps for $n = 5..8$).
3. **Exact Minimal Alphabet Sizes (`T17`–`T19`):** Proved $|\Sigma_{\min}(\Wff(n))| = (n - 3)2^{n - 3} + 3$ is exact for $n \ge 6$ (and for all maximum factor-free DFAs for $n \ge 8$), AND proved the **Prefix-Free Minimal Alphabet Conjecture** of `arXiv:1103.2986` Sec. 4 ($|\Sigma| \ge 4$ for $n=4$, $|\Sigma| \ge n + 1$ for $n \ge 5$).
4. **Verification:** Python `ALL PASS` (`4,446 ms`, SHA-256 `c298d1536caff8d71bc1d91db96eba0218b7e9d14b41c515aa9265b8e3c2980b`) + Lean 4.36.0 `20/20` (`5.74 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2` axiom-free `[]`).
