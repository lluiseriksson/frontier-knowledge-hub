# Lie Metabelian Skew-Symmetric Elements in Group Algebras (`arXiv:2612.05881`) — Exact Finite Group-Algebra Audit, Quantitative Theorem 1 & Lemma 2 Sharpenings & Constructive Lean 4.36.0 Formalization

- **Paper:** Zsolt Adam Balogh, *Lie Metabelian Skew-Symmetric Elements in Group Algebras*, `arXiv:2612.05881` (`math.RA`, Dec 2026).
- **Verifier:** [verify_lie_metabelian_skew_group_algebras.py](src/verify_lie_metabelian_skew_group_algebras.py) (`python -W error`, zero floats, `OVERALL: ALL PASS`, `40 ms`, SHA-256 `e5cbdf17796727d74f5cd2974ad079082f420a6ef0f48481336854ef8f970558`).
- **Lean 4.36.0 Formalization:** [LieMetabelianSkewGroupAlgebras.lean](lean/LieMetabelianSkewGroupAlgebras.lean) (20 theorems, zero external dependencies, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Balogh establishes two main theorems for group algebras $FG$ with the classical involution $g^* = g^{-1}$:
1. **Theorem 1 (Central Infinite-Order Extension):** If $Z(G)$ contains an element $z$ of infinite order, then over **any** field $F$ (arbitrary characteristic, including $\operatorname{char} F = 2$), every multilinear polynomial identity vanishing on $(FG)^-$ (and symmetrically on $(FG)^+$) vanishes on all of $FG$.
2. **Theorem 2 (Complete Characterization without $2$-Elements):** If $G$ has no elements of order $2$ and $\operatorname{char} F = p \ne 2$, then $(FG)^-$ is Lie metabelian $\iff FG$ is Lie metabelian $\iff G$ is abelian, or $p = 3$ with $G' \cong C_3$ and $G' \le Z(G)$.

Our independent zero-float audit and 20-theorem constructive Lean 4.36.0 formalization **verify every algebraic formula, commutator reduction, and proof step in both theorems** (including the full 16-term skew double-commutator coset extractions in Lemma 1 over both extremal $3$-groups of orders $243$ and $81$), and contribute three explicit sharpenings:

1. **Quantitative Separation Threshold for Theorem 1 (`T1`–`T4`, `T20`):** Replaces the existential "sufficiently large $N$" by the explicit threshold $N_0 = M + 1$ whenever all $z$-exponents in $\bigcup_{j=0}^d \operatorname{supp}(B_j)$ lie in $[-M, M]$, formally verified for **both** $(FG)^-$ and $(FG)^+$ across $\mathbb{Z}, \mathbb{F}_2, \mathbb{F}_5$ (`T4`, `T20`).
2. **Sharp Coset-Exponent Bound in Lemma 2 (`centralElement`, `T10`):** Tightens Balogh's $m = s!$ ($s = |G'|$) to $m = \operatorname{lcm}(1, 2, \dots, s)$ (a $144\times$ reduction already at $s = 9$: $2{,}520$ vs $362{,}880$), since $\varphi_g$ permutes each $s$-element coset $xG'$ with cycle lengths in $\{1, \dots, s\}$.
3. **Exact Minimal Counterexample Models for Lemma 1 (`T11`–`T16`):**
   - **Class 2 ($|G_{\mathrm{cl2}}| = 3^5 = 243$, exponent $3$, $G' = Z = C_3 \times C_3$):** Direct full 16-term computation of $T = [[a-a^{-1}, b-b^{-1}], [a-a^{-1}, c-c^{-1}]]$ in $\mathbb{Z}[G_{\mathrm{cl2}}]$ and $\mathbb{F}_3[G_{\mathrm{cl2}}]$ confirms its $a^2 b c \Phi(G)$ component equals $a^2 b c u^{-2} v^{-2}(u-1)(v-1)(v-u) = a^2 b c u^{-2} v^{-2}(uv^2 - u^2 v + u^2 - v^2 + v - u) \ne 0$ (`6` terms, all coeffs $\pm 1$).
   - **Class 3 ($|G_{\mathrm{cl3}}| = |C_3 \wr C_3| = 3^4 = 81$, exponent $9$ with $(ab)^3 = d^{-1}$, $a^3=b^3=c^3=d^3=1$, $G' = C_3 \times C_3$):** Direct full 16-term computation confirms its $a^2 b \Phi(G)$ component equals $a^2 b (c^2 - c^2 d - c + c d^2 + 1 - d) \ne 0$ (`6` terms, all coeffs $\pm 1$), valid over **both** $\mathbb{Z}$ and $\mathbb{F}_3$.

---

## Theorem & Verification Inventory

| Component | Lean 4.36.0 Theorems (`0 Classical.choice`) | Python Exact Verification |
| :--- | :--- | :--- |
| Theorem 1 Universal Core (Skew & Sym, All Chars) | `T1`, `T2`, `T3` ($N_0 = M+1$), `T4` (skew & sym), `T20` ($\mathbb{F}_2[\mathbb{Z} \times H_3]$) | `6` modes (`Z, F_2, F_5` $\times$ `{skew, sym}`), exact $16$-term Laurent expansion |
| Theorem 2 Universal Sufficiency & Group Lemmas | `T5` (universal char-3 central $c^3=1 \implies [[x_1,x_2],[x_3,x_4]]=0$), `T6`, `T7`, `T8`, `T9` (Hall 3-subgroup), `T10` ($\operatorname{lcm}(1..s)$) | Exact divisibility $s=1..12$; $s=9$ `144x` sharpening |
| Lemma 1 Extremal $3$-Groups ($G_{\mathrm{cl2}}, C_3 \wr C_3$) | `T11`–`T13` ($|G_{\mathrm{cl2}}|=243$), `T14`–`T16` ($|G_{\mathrm{cl3}}|=81$, line 346 & 350) | Full 16-term $T$ in $\mathbb{Z}$ and $\mathbb{F}_3$, exact 6-term cosets |
| Heisenberg $H_3(\mathbb{F}_3)$ Positive & Negative Boundaries | `T17` (27 elems), `T18` ($\mathbb{F}_3$ exhaustive `48x48=2,304` pairs), `T19` ($\mathbb{F}_5$ 18-term skew witness) | Exhaustive `48x48` vanish in $\mathbb{F}_3$; 18-term skew witness in $\mathbb{Z}$ & $\mathbb{F}_5$ |
