# Frontier Radar — Sweep #1103: Linearity & Finite Stature for Primitive Graphs of Free Abelian Groups (`arXiv:2612.00523`)

- **Date:** 2026-12-03
- **Paper:** Daniel T. Wise (Weizmann Institute), *Linearity and finite stature for primitive graphs of free abelian groups* ([arXiv:2612.00523](https://arxiv.org/abs/2612.00523), `math.GR`)
- **Contribution:** `#1068` — [`contributions/2026-12-03_primitive_free_abelian_linearity_stature/NOTE.md`](../contributions/2026-12-03_primitive_free_abelian_linearity_stature/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1126` | **Ledger ID:** `LEM-2026-12-03-14809`
- **Running Total:** **3,420 / 3,420** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Key Verified Deliverables

1. **Full Exact $36 \times 36$ $\mathbb{Q}[u]$ Realization of `Prop. 3.1` + NEW Sharp Rank-2 Möbius Threshold (`T1`–`T7`):** Proved $m_0 = q(q-1)(q-k+1) > 0 \iff q \ge \max(2, k)$, edge-restriction invariance $k_C(C) = q^2, k_C(0) = q^3 - q^2$, and $\dim \mathcal{V} = q(3q^2 - kq + k - 2)$; executed Wise's full exact `36 × 36` $\operatorname{Sym}^2$ representation over $\mathbb{Q}[u]$ for $\langle a,b,t \mid [a,b]=1, t^{-1}at=b \rangle$, certifying $X_t X_{t^{-1}} = I_{36}$, $\sigma(a) X_t = X_t \sigma(b)$, exact pinch detection `Eq. (6)`, and exact Shalen degree $\deg_u \widehat{\rho}(g) = k$ (`lead_nnz = 4`) for reduced words of lengths `1..4` (degree `0` on pinches).
2. **Heisenberg Double $D = H *_{\langle a \rangle} H$ & Axiom-Free `Prop. 4.2` Rank-Tangent Filtration (`T8`–`T13`):** Formalized `M^j`, infinite-orbit distinctness, Mathieu's criterion $\langle a \rangle \cap \langle ab \rangle = 0$, and an axiom-free (`[]`) general proof of Wise's filtration step $Y(F_j) \subseteq F_{j+1}$ + centralizer preservation; verified on concrete `4 × 4` Jordan-block nilpotents showing simultaneous `UT_4` class-3 nilpotency of $\langle \exp(Y), S\exp(Y)S^{-1} \rangle$.
3. **Congruence `Lemma 5.1` (Mod-3 Rigidity) & Sharp Mod-2 Counterexample (`T14`–`T17`):** Formalized both $p=3$ and $p \ne 3$ branches + $\bigwedge^2(I+3C) \equiv I \pmod 3$, audited on `GL_3(Z)`, and formalized the sharp mod-2 counterexample $\operatorname{diag}(1, -1)$ (`[]`).
4. **Purity Closure (`Lemma 2.1`) & Virtual-Primitivity Obstruction (`Prop. 7.7`, `T18`–`T20`):** Axiom-free (`[]`) purity closure under intersections/transitivity, modular purity $C \cap mA = mC$, and strictly-ascending-loop index invariance $[A_0 : \phi(A_0)] = d > 1$.
5. **Verification:** Python `ALL PASS` (`20345 ms`, SHA-256 `1a10e5b4da28e3b5e21d3e489160c0b60346b8ce552e5a9a361c4f51148a2530`) + Lean 4.36.0 `20/20` (`2.37 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]`).
