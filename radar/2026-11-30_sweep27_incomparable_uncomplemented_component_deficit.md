# Sweep #27 Radar — Exact Component-Deficit Hierarchy, Sharp $k \le n$ Ceiling, Doubled Non-Degenerate Deficit Law, & Uniform All-$n \ge 5$ Construction (`arXiv:2611.37859`)

**Date:** 2026-11-30  
**Node:** `msi-scout` (Lluis Eriksson, Secondary Lab `192.168.8.116`)  
**Opportunity ID:** `OPP-2026-11-30-42`  
**Contribution Directory:** [`contributions/2026-11-30_incomparable-uncomplemented-component-deficit/`](../contributions/2026-11-30_incomparable-uncomplemented-component-deficit/)

---

## 1. Frontier Target
- **Paper:** Julia Böttcher, Pedram Noohi, Jozef Skokan, & John Talbot, *Pairwise incomparable and uncomplemented families*, [`arXiv:2611.37859v1`](https://arxiv.org/abs/2611.37859) (Nov 2026) — proves Hilton's 1976 conjecture ($\le 2^{n-1}$), Theorem `Main` ($\le 2^{n-1} - 1$ for $k \ge 3$ non-empty, tight for $3 \le k \le n$), and Theorem `3rd` ($\le 2^{n-1} - 2$ for non-degenerate $k \ge 3$, with a $2^{n-1} - 4$ example for $n \ge 6$).

## 2. Novelty & Contributions Delivered
1. **Exact Component-Deficit Hierarchy via Binary Merge-Sort Cost $g_{\mathrm{merge}}(t)$ (OEIS A003314):**
   - Proves $c(\mathcal{D} \cap \overline{\mathcal{I}}) \le F(n, t) = \min(3\cdot 2^{n-3}, t n - g_{\mathrm{merge}}(t)) \le t(n - 1) + 1$ for ALL $n \ge 3, t \ge 1$ (`F(n, 1) = n`, `F(n, 2) = 2n - 2`, `F(n, 3) = 3n - 5`), verified exhaustively across all `28,660` Dedekind downset pairs for $n = 2, 3, 4$ (exact match $2, 4, 6$ at $n = 4$!).
2. **Exact Sharpness of $k \le n$ in `Proposition tight` & Multi-Family Deficit Law:**
   - Proves $\sum_{i=1}^k |\mathcal{A}_i| = 2^{n-1} - 1 \implies k \le n$ (equivalently $\le 2^{n-1} - 2$ for all $k \ge n + 1$), and universally $\sum |\mathcal{A}_i| \le 2^{n-1} - t_{\min}(n, k) \le 2^{n-1} - \lceil (k - 1)/(n - 1) \rceil$.
3. **Doubled Non-Degenerate Deficit Law for $k \ge 4$:**
   - Every coordinate slice meets $\ge k - 1$ families, giving a 4-line proof of Theorem `3rd` for $k \ge 4$ AND upgrading it to $\sum |\mathcal{A}_i| \le 2^{n-1} - 2\,t_{\min}(n - 1, k - 1) \le 2^{n-1} - 2\lceil (k - 2)/(n - 2) \rceil$ ($\le 2^{n-1} - 4$ for $k \ge n + 1$; $\le 2^{n-1} - 6$ for $k \ge 2n - 2$).
4. **Universal Singleton/Co-Singleton Exclusion ($2 \le |A| \le n - 2$) & Complete $n \le 5$ Non-Degenerate Classification:**
   - $n \le 3$: impossible; $n = 4$: exact max $6 = 2^3 - 2$ (Theorem `3rd` sharp at $n = 4$!); $n = 5$: exact max $12 = 2^4 - 4$ for $k = 3$ (72 witness triples) and $k \ge 4$ impossible; $n = 6$: $k = 4, 5$ first appear via $\binom{[6]}{3}$.
5. **Uniform All-$n \ge 5$ Non-Degenerate Construction of Size $2^{n-1} - 4$ with Constant $|\mathcal{A}_2| = 4$:**
   - Extends `2611.37859`'s Conclusion from $n \ge 6$ ($|\mathcal{A}_2| = 5$) to ALL $n \ge 5$ (hitting the exact $n = 5$ optimum 12!), formally verified parametrically for **every** $n \ge 5$ in Lean 4.36.0 (`all_n_ge_5_construction_valid` + `all_n_ge_5_exact_cardinality`).

## 3. Verification & Audit
- **Python (`python -W error`):** `CHECK1–CHECK5` all PASS (`1,040` recurrence pairs, `28,660` Dedekind downset pairs, `16,383` subsets of $2^{[4]}$, `72` $n=5$ witness triples, $n = 5..9$ uniform construction + $n=6$ minimal-$|\mathcal{A}_2|=2$ `[13,2,13]` + $k=5$ non-deg, AST 0 floats / 0 `float()` / 0 `ast.Div`, `SHA256-16: b3422ead1bb86980`).
- **Lean 4.36.0 (`-DwarningAsError=true`):** `EXIT 0`, **12/12 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
- **Anti-Overlap:** Zero overlap with `pc-main` (Erdős #86), `lenovo-ym` (4D lattice Yang-Mills), `lenovo-overflow`, or MSI `F30`.
