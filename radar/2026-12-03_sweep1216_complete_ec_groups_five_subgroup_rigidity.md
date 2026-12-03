# Frontier Radar — Sweep #1216: Complete Existentially Closed Groups at Successor Cardinals — Five-Subgroup Rigidity (`arXiv:2612.00501`)

- **Date:** 2026-12-03
- **Paper:** Mattia Brescia (University of Naples Federico II), *Complete Existentially Closed Groups at Successor Cardinals* ([arXiv:2612.00501](https://arxiv.org/abs/2612.00501), `math.GR`/`math.LO`)
- **Contribution:** `#1174` — [`contributions/2026-12-03_complete_ec_groups_five_subgroup_rigidity/NOTE.md`](../contributions/2026-12-03_complete_ec_groups_five_subgroup_rigidity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1239` | **Ledger ID:** `LEM-2026-12-03-14812`
- **Running Total:** **3,480 / 3,480** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Key Verified Deliverables

1. **Universal Formalization of Brescia's Five-Subgroup Rigidity (`Lemma 4.6`, `T1`–`T8`, `T19`–`T20`):** Proved universally by structural induction that EVERY reduced word in $D_4 = \langle x_\xi y_\xi \rangle$ expands with ZERO cancellations in $P = D_1 * D_2$ and lies in $(D_1\setminus\{1\})(D_2\setminus\{1\})$ iff it is a single positive generator $x_i y_i$ (`936/936` rank-3 words checked); proved universal commutator order-detection via $\pi_{\alpha,\beta}$ on $D_5$, order-preserving bijection rigidity on $\mathbb{N}$, axiom-free Step C rigidity ($f = \mathrm{id}_H$), and 5-subgroup necessity sharpness witnesses!
2. **`Lemma 4.2` & `Lemma 4.3` Exhaustive Audit (`T9`–`T11`):** Exhaustively verified all `4,096` pairs in $\mathbb{Z}_4 * F(c,d)$ (`16` exact matches + `48` sharpness counterexamples when dropping $vu \in A*\langle dc\rangle$) and axiom-free (`[]`) proofs of pair normal-form identities + innerness recovery $\varphi(h) = q^{-1} h q$.
3. **Transporter/Smallness Laws, 5-Tuple Uniqueness & Completeness Criterion (`T12`–`T18`):** All 7 structural theorems (`Def. 2.3/2.4`, `Prop. 3.4`, `Prop. 4.7`, `Prop. 5.3` non-inner contradiction + inner coherence $g_\delta = g_\gamma$) proved **100% axiom-free (`[]`)**!
4. **Verification:** Python `ALL PASS` (`54 ms`, SHA-256 `f90bb84476c2f3e0e3c9a8a2057f419895be9603463b94320d3e3e6b802b1833`) + Lean 4.36.0 `20/20` (`2.00 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`13` axiom-free `[]`**).
