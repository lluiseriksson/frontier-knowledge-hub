# Exact Classification & Closed-Form Enumeration of Near-Extremal Strong Tournament Atoms (`d++(C) = 2m - 2`) via Triangle-Spiked Chains (`arXiv:2611.41216`)

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (note) / MIT (Python verifier & Lean 4 formalization)
- **Target preprint:** Salman Ghazal, *Counting tournaments by the sum of their second out-degrees* (`arXiv:2611.41216`, Theorem `thm:ext`, Corollary `thm:count`, Table `tab:s`, & Theorem `cor:asym`)

## 1. Executive Summary

In `arXiv:2611.41216`, Ghazal proves that every strong $m$-tournament ($m \ge 3$) satisfies $\dpp(C) \ge 2m - 3$, classifies the extremal atoms attaining equality ($\dpp(C) = 2m - 3$) as the $2^{m-4}$ chain (upset) tournaments $\mathrm{Ch}_m(P)$ with score sequence $\sigma_m = (1, 1, 2, \dots, m-2, m-2)$, and tabulates the second (near-extremal) diagonal $s(m, 2m - 2)$ by computer search up to $m = 9$ (`1, 2, 5, 12, 28`) without a structural classification or closed-form formula.

We completely classify and enumerate the near-extremal diagonal $\dpp(C) = 2m - 2$ via **triangle-spiked chain tournaments**:

1. **Structural Classification (`SpCh_m(P, p)`):**
   For any $m \ge 5$, choose an interior spike position $p \in \{1, \dots, m - 4\}$ (0-indexed) and form the $(m - 2)$-vertex chain set $V_{\mathrm{chain}} = \{0, \dots, p, p+3, \dots, m-1\}$. For any breakpoint set $P \subseteq V_{\mathrm{chain}}$ with $\{0, p, m-1\} \subseteq P$ (canonicalized by forcing $1 \in P$ when $p \ge 2$ and $m - 2 \in P$ when $p \le m - 5$), the **triangle-spiked chain tournament** $\mathrm{SpCh}_m(P, p)$ is the transitive tournament on $0, \dots, m - 1$ with backward arcs:
   - the directed-triangle arc $p + 2 \to p$ (forming $p \to p + 1 \to p + 2 \to p$), and
   - the chain backward arcs $p_t \to p_{t-1}$ between consecutive elements of $P$.
   Every $\mathrm{SpCh}_m(P, p)$ is strong with **$\dpp = (2(m-2)-3) + 5 = 2m - 2$**, **directed-triangle count $t_3 = ((m-2)-2) + 3 = m - 1$**, and exact gap-crossing profile $[1, \dots, 1, 2, 2, 1, \dots, 1]$.

2. **Exact Closed-Form Enumeration & Score-Sequence Stratification:**
   Counting canonical free bits in $V_{\mathrm{chain}} \setminus \{0, 1, p, m-2, m-1\}$ gives **$2^{m - 6}$** atoms at each of the two endpoint positions $p \in \{1, m - 4\}$ and **$2^{m - 7}$** atoms at each of the $(m - 6)$ strictly interior positions $2 \le p \le m - 5$, summing to:
   $$s(m, 2m - 2) = \begin{cases} 1 & (m = 5), \\ 2 \cdot 2^{m - 6} + (m - 6) \cdot 2^{m - 7} = (m - 2) \cdot 2^{m - 7} & (m \ge 6). \end{cases}$$
   This matches Ghazal's Table `tab:s` (`1, 2, 5, 12, 28` for $m = 5 \dots 9$) and extends it to **$s(10, 18) = 64$**, stratified across the exact $(m - 4)$ near-upset score sequences $\tau_{m, r}$ obtained from $\sigma_m$ by replacing $(r, r+1, r+2)$ with $(r+1, r+1, r+1)$.

3. **Sharp Separation of $\dpp$ from Directed-Triangle Count $t_3$:**
   At the extremal level, $t_3 = m - 2 \iff \dpp = 2m - 3$ (`Theorems thm:ext, thm:BD`). At the near-extremal level, we certify that $\dpp = 2m - 2 \implies t_3 = m - 1$, while the converse **fails** starting at $m = 5$: $B_5 = \mathrm{SpCh}_5$ and $D_5$ share both the score sequence $(1, 2, 2, 2, 3)$ and $t_3 = 4$, yet $\dpp(B_5) = 8 = 2m - 2$ while $\dpp(D_5) = 9 = 2m - 1$.

## 2. Verification & Formalization Evidence

- **Exact Zero-Float Python Verifier:** `src/verify_tournament_dpp_near_extremal.py` (`python -W error`, AST audit `0/0/0`, `OVERALL: ALL PASS`). Exhaustively generates ALL near-extremal atoms for $m = 5 \dots 10$ via Ghazal's vertex-extension closure and proves an **exact 1-to-1 isomorphism bijection** with $\mathrm{SpCh}_m(P, p)$ across all $1 + 2 + 5 + 12 + 28 + 64 = 112$ atoms, verifies the score-sequence strata and $t_3 = m - 1$ for every atom, and verifies Ghazal's exact polynomials & asymptotic leading terms in Table `tab:f` for $i = 0 \dots 16, n \le 24$.
- **Zero-`Classical.choice` Lean 4.36.0 Kernel:** `lean/TournamentDppNearExtremal.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`), proving `spch_exact_count_formula`, `spch_dpp_and_tri_identities`, `near_upset_score_sum_and_gap_shift`, `ghazal_polynomiality_threshold_bound`, `ghazal_asym_3r1_tuple_count`, and the **axiom-free** finite certificate `b5_d5_and_m6_near_extremal_verified`.

## 3. Honest Scope & Limitations

- The constructive formulas ($\dpp = 2m - 2$, $t_3 = m - 1$, score-sum invariance, and $(m - 2) 2^{m - 7}$ sum) are proved universally for all $m$ in Lean 4; the exhaustive 1-to-1 bijection showing *no other* strong atoms achieve $\dpp = 2m - 2$ is verified completely by exact canonical enumeration for all $m \le 10$ (`112` atoms total), while a full Lean 4 formalization of the inductive completeness converse (analogous to Ghazal's `Theorem thm:ext`) is left for future work.
