# Radar Sweep #121 — Splitting Automorphisms of Finite $p$-Groups (`arXiv:2611.38799`)

- **Date:** 2026-12-01
- **Source:** Jiang Yang, *"Unbounded derived length for finite $p$-groups with a splitting automorphism"* (`arXiv:2611.38799`, `math.GR`) — Kourovka Notebook Problem 15.96(a)
- **Opportunity ID:** `OPP-2026-12-01-143`
- **Contribution #134:** [`contributions/2026-12-01_splitting_aut_cyclotomic_dvr_sharp/NOTE.md`](../contributions/2026-12-01_splitting_aut_cyclotomic_dvr_sharp/NOTE.md)
- **Target Repos:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/algebra-formal`

## Summary of Unconditional Contributions
1. **Sharp Abelian Norm-Zero Rank Barrier over $\mathbb{Z}_p[\zeta_p]$:** Classifies every finite abelian $p$-group $A$ with norm-zero order-$p$ automorphism as $A \cong \bigoplus \mathbb{Z}[\zeta_p]/(\pi^{e_i})$ with $d(A) = \sum \min(e_i, p - 1)$, proving $d(A) \le p - 2 \implies pA = 0$ and $|A| \le p^{p-2}$ — establishing that Yang's $d(A) = p - 1$ ($d(B) = p$) is **exact and unimprovable** for unbounded families.
2. **Exponential Base-Size & Generator-Count Reduction via $A_e = \mathbb{Z}[\zeta_p]/(\pi^e)$:** Replaces Yang's $p^{a(p-1)}$ ($a \ge 2$) by arbitrary-length $A_e$ ($|A_e| = p^e$, $d(B) = \min(e, p-1) + 1$), cutting base size by $3{,}125\times$ at $p = 5, e = 3$ ($|A_3| = 125$ vs $390{,}625$, $d(B) = 4 < 5$; 0-axiom Lean 4 cert) and $40{,}353{,}607\times$ at $p = 7, e = 3$ ($|A_3| = 343$ vs $13.8\text{B}$, $d(B) = 4 < 7$).
3. **Inner-Splitting Restricted Burnside Obstruction:** Proves unconditionally (`[propext]`-only in Lean 4) both $(gt)^k = (\prod_{j=0}^{k-1} \alpha^j(g)) t^k$ and that an inner splitting automorphism of order $q$ forces $\exp(B) \mid q$, hence bounded $\mathrm{dl}(B) \le \mathrm{dl}(R(d, q))$ by Zelmanov's RBP.
4. **Exhaustive Finite Wreath-Product Certifications ($p = 2$):** Exhaustively verifies $g\alpha(g)\cdots\alpha^7(g) = 1$ on all `1,024` elements of $C_4 \wr C_4$ (`dl=2, d=2, |alpha|=8`, 0-axiom Lean cert) and constructs $B \le D_8 \wr C_8$ on $A_3 = \mathbb{Z}/8\mathbb{Z}$ (`dl=3, d=2, |alpha|=8`, `33,554,432×` smaller ambient group than Yang's $a = 4$).

## Verification
- **Python (zero-float):** `python -W error contributions/2026-12-01_splitting_aut_cyclotomic_dvr_sharp/src/verify_splitting_aut_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `1490be5aa5abcd1c2709318194b0f4e532473188869c91ddcb6cbce049c9f88c`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `contributions/2026-12-01_splitting_aut_cyclotomic_dvr_sharp/lean/SplittingAutSharp.lean` -> `EXIT 0`, `6/6` theorems (`2/6` literally 0-axiom, `3/6` `[propext]`-only), `0 sorry`, `0 warnings`, `0 Classical.choice`.
