# Sweep #4229 — Five Exact Errata, Pure-`Nat` Weighted AM-GM & Non-Asymptotic Strengthening of Gillott–Randall Shaw's Hypergraph Non-Jumps (`arXiv:2612.05804`)

- **Date:** 2026-12-04
- **Paper:** Benjamin Gillott & Benedict Randall Shaw (Cambridge), *A note on hypergraph non-jumps*, `arXiv:2612.05804` (`math.CO`)
- **Contribution:** [#4129 — `contributions/2026-12-04_hypergraph_non_jumps/NOTE.md`](../contributions/2026-12-04_hypergraph_non_jumps/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4252` | **Lemma ID:** `LEM-2026-12-04-333315655`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`24 ms`, SHA-256 `e2fef74d4a1d909bb34f326a0a69e8754efaa8da6d7e5b01b145b29be5ecf7bc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Contributions
1. **Universal Pure-`Nat` Weighted AM-GM & Lemma 1 Repair (`T1`–`T5`):** Proves $(r+s)^{r+s} a^r b^s \le r^r s^s (a+b)^{r+s}$ universally with zero calculus or `Classical.choice`, repairing Lemma 1's line 73 boundary division-by-zero ($a \in \{0,1\}$) and typo (`w(G)` vs `w_G(v)`).
2. **Five Exact Errata Refuted & Repaired (`T6`–`T11`):** (F1) Line 95 spurious $(5s)!$ numerator violates universal $\lambda(G) \le 1/(5s)!$ by $576/125 = 4.608\times$ at $s=1$ (`120/3125 > 1/120`, off by $10! = 3{,}628{,}800\times$ at $s=2$); (F2) Line 98 omits $\lambda(G)$ (off by $27\times$ on $K_3^{(3)}$, $\infty$ on empty graph); (F3) Line 87 interval $[\frac{9}{2}(1-\delta_3), \frac{9}{2})$ exceeds $1$ for all $\delta_3 < 7/9$, repaired to Peng scaling $\frac{9}{2}\frac{r!}{r^r} \le 1$ universally for all $r \ge 3$; (F5) Line 107 index $i=0,\dots,r-1$ refuted universally for ALL $r \ge 6$ via $2^r r! < r^r$ ($\ell > r$).
3. **Non-Asymptotic Strengthening of `thm:largeinterval` (`T12`–`T20`):** Proves exact telescoping $P(r, r_*) = \prod_{m=r-r_*}^{r-1} (1+1/m)^{-m}$, pure-`Nat` twin $e$-sequence monotonicity $(1+1/m)^m < (1+1/(m+1))^{m+1} < (1+1/(m+1))^{m+2} < (1+1/m)^{m+1}$ and $(m+1)^m < 3 m^m$ (via $v_5 = 46656/15625 < 3$), strict decrease $P(r+1, r_*) < P(r, r_*)$ approaching $e^{-r_*}$ from above, and universal explicit constant $P(r, r_*) > 3^{-r_*}$ for **every $r \ge r_* + 1$** (eliminating "sufficiently large $r$" and extending from $r \ge r_* + 2$ down to $r \ge r_* + 1$ via $K_1^{(1)}$).
