# Sweep #3786 — Exact Group-Algebra Audit, Quantitative Theorem 1 & Lemma 2 Sharpenings & Constructive Lean 4 Formalization of Balogh's Lie-Metabelian Skew-Symmetric Group Algebras (`arXiv:2612.05881`)

- **Date:** 2026-12-04
- **Paper:** Zsolt Adam Balogh, *Lie Metabelian Skew-Symmetric Elements in Group Algebras*, `arXiv:2612.05881` (`math.RA`)
- **Contribution:** [#3685 — `contributions/2026-12-04_lie_metabelian_skew_group_algebras/NOTE.md`](../contributions/2026-12-04_lie_metabelian_skew_group_algebras/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-3809` | **Lemma ID:** `LEM-2026-12-04-333315652`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`40 ms`, SHA-256 `e5cbdf17796727d74f5cd2974ad079082f420a6ef0f48481336854ef8f970558`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Contributions
1. **Universal Theorem 1 & Theorem 2 Formalization (`T1`–`T5`, `T9`, `T20`):** Proves quantitative support separation $N_0 = M + 1$ for both $(FG)^-$ and $(FG)^+$ across all characteristics (explicitly verified in $\mathbb{F}_2[\mathbb{Z} \times H_3(\mathbb{F}_3)]$), universal characteristic-3 sufficiency ($c \in Z, c^3=1, [R,R] \subseteq (c-1)R \implies [[R,R],[R,R]]=0$), and the Hall three-subgroup step (`T9`).
2. **Exact Full 16-Term Skew Double-Commutator Verification on Both Extremal Lemma 1 $3$-Groups (`T11`–`T16`):** Certifies the class-2 group $G_{\mathrm{cl2}}$ (order `243`, exp `3`, coset $a^2 b c u^{-2}v^{-2}(u-1)(v-1)(v-u)$) and the class-3 maximal-class group $C_3 \wr C_3$ (order `81`, exp `9` with $(ab)^3=d^{-1}$, coset $a^2 b(c^2 - c^2 d - c + c d^2 + 1 - d)$) in both $\mathbb{Z}$ and $\mathbb{F}_3$ (exact `6`-term supports).
3. **Heisenberg Boundaries & Lemma 2 Sharpening (`T10`, `T17`–`T19`):** Exhaustively certifies Lie metabelianity of $\mathbb{F}_3[H_3(\mathbb{F}_3)]$ (`48x48 = 2,304` commutator pairs vanish) vs `18`-term skew refutation in $(\mathbb{F}_5[H_3(\mathbb{F}_3)])^-$ and $\mathbb{Z}[H_3(\mathbb{F}_3)]^-$; sharpens Lemma 2's $m = s!$ to $\operatorname{lcm}(1..s)$ (`144x` smaller at $s=9$: `2,520` vs `362,880`).
