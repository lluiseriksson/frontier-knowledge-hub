# Radar Sweep #268 — Complete FPT vs. $W[1]$-Hardness Dichotomy Resolving Open Question #1 for Prescribed-Quota Fair & Efficient Chore Allocation

- **Date:** 2026-12-02
- **Source:** Nicholas Teh (University of Oxford), [`arXiv:2612.00556`](https://arxiv.org/abs/2612.00556) (*"Computing Fair and Efficient Indivisible Chore Allocations with Bounded Surplus"*, Dec 2026), Section 7 Open Question #1
- **Opportunity ID:** `OPP-2026-12-02-293` (Status: **CLOSED — FULLY VERIFIED & LEAN-FORMALIZED**)
- **Contribution:** `#247` — [`contributions/2026-12-02_chore_surplus_fpt_w1_dichotomy/`](../contributions/2026-12-02_chore_surplus_fpt_w1_dichotomy/NOTE.md)

## Key Finding

We completely resolve Open Question #1 of Nicholas Teh (`arXiv:2612.00556`, Sec. 7: *"can the dependence on $S(q)$ be improved to $f(S(q))\,\mathrm{poly}(n,m)$?"*) via a sharp complexity dichotomy between unweighted (`EF1`) and weighted (`WEF1`) entitlements:
1. **Equal Entitlements (`EF1 + fPO`) — YES, FPT in $S(q)$:** Core-Concentration ($|L_h| \le S + |H| \le 2S$, tie-immune $T_h \subseteq P_h$ for $q_h \ge 3$, 2-slot free-core matching for $q_h = 2$) solves Prescribed Quota `EF1+fPO` in $(2S^2 + 2S + 1)^S\,\mathrm{poly}(n,m)$ time!
2. **Weighted Entitlements (`WEF1 + fPO` & `WEF1 + PO`) — NO, $W[1]$-Hard & STRONGLY $W[1]$-Hard:**
   - $k$-Subset Sum reduction with $|H(q)| = 2$ heavy agents and $S(q) = k+1$ proves $W[1]$-hardness for both `WEF1+fPO` and `WEF1+PO`.
   - Multicolored Clique reduction via Exact Vector-Sum Compression ($S(q) = \frac{3k^2-k}{2}$, $\lambda \equiv 1$, all costs & entitlements polynomial $O(k^8 n)$) proves **strong (unary) $W[1]$-hardness** and rules out $f(S(q))(m+C_{\max})^{o(\sqrt{S(q)})}$ under ETH.
3. **Tight-Subgraph Complementary-Slackness Reduction:** Reduces inner weighted matching to unweighted matching on $E^*(q)$ and solves generic/unique-fPO instances in polynomial time even for unbounded $S(q)$.

## Artifacts & Verification
- Exact zero-float Python verifier: `contributions/2026-12-02_chore_surplus_fpt_w1_dichotomy/src/verify_chore_surplus_fpt_w1_dichotomy.py` (`OVERALL: ALL PASS`, SHA-256 `c48fca3da95bebc58dc5a7f6c5c9a7f0aa64f6630412677a1ed3f125c77d7dde`).
- Zero-dependency Lean 4.36.0 proof: `contributions/2026-12-02_chore_surplus_fpt_w1_dichotomy/lean/ChoreSurplusFPTW1Dichotomy.lean` (`20/20` theorems, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2/20` zero-axiom theorems).
