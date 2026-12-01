# Frontier Radar #55 — Forensic Audit & Explicit Stability of Fan–Chen's Proof of the 1988 MMS Conjecture (`arXiv:2611.41040v1`)

**Date:** 2026-12-01  
**Sweep:** #55 (`OPP-2026-12-01-72`, Contribution #64)  
**Target:** L. Fan & Y. Chen, *A proof of the Manickam–Miklós–Singhi conjecture*, [`arXiv:2611.41040v1`](https://arxiv.org/abs/2611.41040v1) (submitted 2026-11-30).  
**Contribution Package:** [`contributions/2026-12-01_mms-conjecture-formal-audit-and-effective-stability/NOTE.md`](../contributions/2026-12-01_mms-conjecture-formal-audit-and-effective-stability/NOTE.md)

---

## 1. Frontier Assessment (`arXiv:2611.41040v1`)

Fan & Chen announced a complete resolution of the 1988 Manickam–Miklós–Singhi conjecture ($n \ge 4k$), together with a qualitative/ineffective stability theorem (Theorem 1.2), hypergraph fractional matching stability (Corollary 4.1), and a proof + stability for the Milojević–Sudakov weighted Bernoulli sum conjecture for $0 < p \le 1/4$ (Corollary 4.2).

**Two immediate audit & sharpening imperatives:**
1. The paper's pivotal inequality — Lemma A.1 (`F(v, a) > 0` on $[0, 1/7] \times [3/11, 9/(16+9v)]$) — has a razor-thin minimum (`+0.0006076` at $(1/7, 63/121)$) and was left as an uncertified *"exact computer calculation"* (alongside Prop. 2.3 and the small-$k$ checks $(17,4)/(21,5)/(25,6)$, where $(17,4)$ has margin `+0.000758`).
2. Theorem 1.2's stability constant $C$ was proved purely by non-constructive compactness ($c/b \to 1$), giving no explicit constant $C$ and no lower bound on $C_{\mathrm{opt}}$.

---

## 2. Direct Contributions Built & Verified (Contribution #64)

| Result | Scope & Precision | Verification |
|---|---|---|
| **Thm 1: First Machine-Checked Audit of `2611.41040v1`** | Exact 2-subrectangle 2D barycentric Lean 4 proof of Lemma A.1 (`deg=(18,7)`, `7(9-16a-9va) = (3/11)(119-9u)(1-w)` cancellation), plus formal proofs of Prop. 2.3 (all $k \ge 8$, 4/4 polynomials), small-$k$ equality $(17,4)/(21,5)/(25,6)$ (0 axioms), and Lemmas 2.2, 2.4, $H_0$. **All algebraic & computational claims verified sound.** | Lean 4 `fan_chen_lemma_a1_2d_bernstein_positivity`, `fan_chen_prop23_all_k_ge_8`, `fan_chen_small_k_equality_certs` (0 axioms), `fan_chen_lemmas_22_24_h0_all_k` (`9.37s`, `0 Classical.choice`) |
| **Thm 2: Sharp Lower Bound $C_{\mathrm{opt}} \ge \frac{209}{34}$** | Exact all-$k \ge 4$ formula $C_4(k) = \frac{418k^4-735k^3+320k^2+15k-18}{(4k-3)(k-1)(17k^2+11k-6)} \uparrow \frac{209}{34} \approx 6.1471$ on $(4^{4k-3}, -(4k-3)^4)$ at $n = 4k+1$, matched at $p = 1/4$ by $Y = 1 - \varepsilon - (B_2+B_3+B_4+B_5)$. | Lean 4 `mms_stability_sharp_lower_bound_209_34_all_k` + Python `MOD3` |
| **Thm 3A: Explicit Bernoulli / Milojević–Sudakov Stability $C_{\mathrm{Bern}} = 201$** | First explicit stability constant for Corollary 4.2 ($0 < p \le 1/4$): $\Pr(E \triangle \{B_1 = 1\}) \le 201(\Pr(E) - p)$, certified in 2 dyadic 1D barycentric intervals (`deg 6`). | Lean 4 `mms_bernoulli_explicit_stability_201` + Python `MOD4` |
| **Thm 3B: Uniform Effective MMS Stability $C_{\mathrm{eff}}(k \ge 7) = 1201$** | Eliminates compactness completely: $C \le 1201$ for ALL $k \ge 7, n \ge 4k$ (4 dyadic 2D Bernstein rectangles), $C \le 41$ for ALL $k \ge 2, n \ge \max(5k, 35)$, $C_2 \le 7$ for $k = 2, n \ge 8$, and explicit global finite-pocket ceiling. | Lean 4 `mms_regime_5k_stability_41_and_k2_bound_7`, `mms_uniform_k_ge_7_stability_1201_bounds` + Python `MOD5` |

---

## 3. Next Queued Frontier Targets (Sweep #56+)

- `arXiv:2611.41062v1` (He–Ma, *Sharp fractional clique packings in clique-free graphs*, 2026-11-30).
- `arXiv:2611.41076v1` (Douai, *On the lower bounds of the variance of a reflexive polytope*, 2026-11-30).
- `arXiv:2611.41011v1` (Xiao–Yang, *Prescribed number fields in single degree Turán spectra*, 2026-11-30).
- Check `airr.science` lightweight 5h QA window once UTC $\ge$ `10:00Z` (`11:00 CET`).
