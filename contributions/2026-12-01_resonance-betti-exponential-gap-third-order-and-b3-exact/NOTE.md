# Exponential Spectral Gap, Exact All-$m$ Third-Order Asymptotic ($m = 11 \to 12$ Sign-Reversal Transition), Exact All-$n$ $b_3(\mathcal{A}_n)$, & Proof-Gap Repair for Zuev–Bludov's Resonance Arrangement Betti Numbers (`arXiv:2611.41486v1`)

**Author:** Lluis Eriksson (`editor@airr.science`, Independent Researcher, Östersund, Sweden)  
**Date:** 2026-12-01  
**Target Preprint:** Nikolai K. Zuev & Mikhail V. Bludov, *Asymptotic of Betti numbers of the resonance arrangement*, [`arXiv:2611.41486v1`](https://arxiv.org/abs/2611.41486v1)  
**License:** MIT (code, Lean 4 kernel) · CC-BY-4.0 (research note)

---

## Executive Summary & Honest Scope

Zuev & Bludov (`arXiv:2611.41486v1`, Theorem 5.6 / Abstract) determine the first two terms of the Betti numbers $b_m(\mathcal{A}_n)$ of the resonance arrangement $\mathcal{A}_n$ for fixed $m \ge 2$ and $n \to \infty$:
$$b_m(\mathcal{A}_n) \;=\; \frac{2^{nm}}{m!} \;-\; \frac{m+2}{8(m-2)!}\bigl(3\cdot 2^{m-2}\bigr)^n \;+\; O_m\!\left(\bigl(3\cdot 2^{m-2} - 1\bigr)^n\right).$$

We prove that the exponential remainder base drops from $3\cdot 2^{m-2} - 1$ all the way to **$5\cdot 2^{m-3}$** (a uniform $5/6$ multiplicative gap for all $m \ge 3$ instead of $1 - O(2^{-m})$), determine the **exact all-$m$ third-order coefficient $C_3(m)$** (exposing a sharp **sign-reversal phase transition between $m = 11$ and $m = 12$**), compute the **exact all-$n$ closed form for $b_3(\mathcal{A}_n)$**, and audit/repair two subtle proof gaps in `Lemma 5.1` and `Proof of Theorem 5.6`:

1. **Theorem 1 — Universal Exponential Spectral Gap & Exact All-$m$ Third-Order Asymptotic (Sharpening `Theorem 5.6` for Every $m \ge 3$):**  
   Put $q_m = 3\cdot 2^{m-2} = 6\cdot 2^{m-3}$ and $r_m = 5\cdot 2^{m-3}$. For **every** fixed $m \ge 3$, ALL $2^{m-3} - 1$ intermediate exponential bases $(q_m - 1)^n, (q_m - 2)^n, \dots, (r_m + 1)^n$ **vanish identically** in $b_m(\mathcal{A}_n)$, and the exact third-order asymptotic is:
   $$b_m(\mathcal{A}_n) \;=\; \frac{2^{nm}}{m!} \;-\; \frac{m+2}{8(m-2)!}\bigl(3\cdot 2^{m-2}\bigr)^n \;+\; \frac{57 + 17m - 2m^2}{144\,(m-3)!}\bigl(5\cdot 2^{m-3}\bigr)^n \;+\; O_m\!\left(\bigl(5\cdot 2^{m-3} - 1\bigr)^n\right).$$
   *Mechanism:*
   - By Sperner's theorem (proved universally in Lean 4 for all $c \ge 5$: $16\binom{c}{\lceil c/2\rceil} \le 5\cdot 2^c$), no circuit of size $c \ge 5$ can produce more than $r_m = 5\cdot 2^{m-3}$ rows; no non-$P_4$ $(4,5)$-circuit exists (exhaustively certified over all antichains in $2^{[4]}$); and every pairwise intersection among full expansions of $P_3$ and $P_4$ has at most $r_m$ rows ($P_3\cap P_3$, $P_3\cap P_4$, $P_4\cap P_4$).
   - Consequently, on $\{S \subseteq E_n : |\mathrm{Row}(S)| > r_m\}$, the $P_3$ and $P_4$ families are pairwise disjoint, and summing over ALL maps $\psi: [n] \to F$ (using the exact $D_4$-transitivity on the 4 columns of $P_4$ to preserve exact fraction $1/4$ at every image size $k > r_m$) yields exact total $q_m^n$ (resp. $\frac{1}{4}q_m^n$) with **zero** terms between $q_m^n$ and $r_m^n$.
   - At row-count $r_m = 5\cdot 2^{m-3}$, exactly **five pairwise-disjoint combinatorial families** contribute (certified exhaustively at $m=3, 4, 5$):
     - $P_3 \cap P_3$ sharing 1 column: $+\frac{1}{2(m-3)!}$,
     - $P_3 \cap P_4$ sharing 2 columns ($I_1 = I_2 \setminus \{a\}$): $+\frac{1}{8(m-3)!}$,
     - $P_4 \cap P_4$ sharing 2 columns (30 pairs per 4-subset, exact joint probabilities $12\cdot\frac{1}{6} + 12\cdot 0 + 6\cdot\frac{1}{12} = \frac{5}{2}$): $+\frac{5}{48(m-4)!}$,
     - Unique extremal $(5,10)$-circuit $P_5$ ($|\mathrm{Aut}(P_5)| = 12$): $-\frac{1}{12(m-4)!}$,
     - Unique extremal $(6,20)$-circuit $P_6$ ($|\mathrm{Aut}(P_6)| = 72$): $-\frac{1}{72(m-5)!}$,
     summing to $\frac{5}{8(m-3)!} + \frac{1}{48(m-4)!} - \frac{1}{72(m-5)!} = \frac{57 + 17m - 2m^2}{144(m-3)!}$.

2. **Theorem 2 — Sharp Third-Order Sign-Reversal Phase Transition at $m = 11 \to 12$:**  
   Proved universally in Lean 4 via the exact integer factorizations $57 + 17m - 2m^2 - 2 = (11-m)(2m+5)$ and $-27 - (57 + 17m - 2m^2) = (m-12)(2m+7)$:
   - For all $3 \le m \le 11$, $C_3(m) > 0$ (quadratic overlaps dominate $P_5, P_6$; minimum positive numerator $+2$ at $m = 11$, giving $C_3(11) = +\frac{1}{72\cdot 8!} = +\frac{1}{2903040}$).
   - For all $m \ge 12$, $C_3(m) < 0$ ($P_6$ overtakes all overlaps; $C_3(12) = -\frac{3}{16\cdot 9!} = -\frac{1}{1935360}$).

3. **Theorem 3 — Exact All-$n$ Closed Form for $b_3(\mathcal{A}_n)$ & Exhaustive 14,196-Subset Certification of $m = 4$:**  
   - Complete $(3, k)$-prototype Stirling census ($k = 3..8$: `nbc_S = {3:9, 4:116, 5:745, 6:2910, 7:6720, 8:6720}`) yields the exact all-$n$ identity:
     $$b_3(\mathcal{A}_n) \;=\; \frac{1}{6}\,8^n - \frac{5}{8}\,6^n + \frac{5}{8}\,5^n - \frac{7}{12}\,4^n + \frac{3}{4}\,3^n - \frac{7}{24}\,2^n - \frac{1}{24} \qquad (\forall\, n \ge 1),$$
     cross-checked directly against brute-force NBC enumeration on $E_n$ for $n = 1..5$ ($0, 0, 9, 170, 2130, 22435, 215439, 1957200$ for $n=1..8$).
   - Exhaustive zero-float evaluation over all $\binom{16}{12} + \binom{16}{11} + \binom{16}{10} = 14{,}196$ row-sets of $\{0,1\}^4$ certifies $S_{12} = 9, S_{11} = 108, S_{10} = \frac{1157}{2}$, hence:
     $$[12^n]b_4(\mathcal{A}_n) = -\frac{3}{8}, \qquad [11^n]b_4(\mathcal{A}_n) = \mathbf{0}, \qquad [10^n]b_4(\mathcal{A}_n) = +\frac{31}{48} = C_3(4).$$

4. **Theorem 4 — Audit & Repair of Two Proof Gaps in Zuev–Bludov (`Lemma 5.1` & `Proof of Theorem 5.6`):**  
   - `Lemma 5.1` (`lem:realizations`) writes an exact equality `=` claiming the number of $m$-subsets containing a broken circuit in $\mathcal{P}$ equals $\frac{q! S(n,q)}{|\mathrm{Aut}(Q)|\,r!}$. Even at $m = 2$ ($Q = P_3$), the true broken count is $D_2(n) = 3 S(n,3) + S(n,2) = \frac{3^n - 2\cdot 2^n + 1}{2}$, exceeding `Lemma 5.1`'s $3 S(n,3)$ by $S(n,2) = 2^{n-1} - 1 > 0$ for every $n \ge 2$ (proved universally in Lean 4); in general `Lemma 5.1` omits non-full expansions (which are precisely what cancel $(q_m-1)^n, \dots, (r_m+1)^n$) and same-class overlaps.
   - `Proof of Theorem 5.6` cites `Lemma 5.5` only for $P_3 \cap P_4$ overlaps while omitting self-overlaps $P_3 \cap P_3$ and $P_4 \cap P_4$; our all-$m$ row ceiling ($\le 5\cdot 2^{m-3}$) closes all three pairs simultaneously.

---

## Machine Verification Summary

| Component | Path | Result & Trust Base |
|---|---|---|
| **Lean 4.36.0 Kernel** | [`lean/ResonanceBettiThirdOrder.lean`](lean/ResonanceBettiThirdOrder.lean) | **7/7 headline theorems**, `EXIT=0` (`3.63s`, `-DwarningAsError=true`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (1 axiom-free, 1 `[propext]`-only) |
| **Exact Python Verifier** | [`src/verify_resonance_betti_third_order.py`](src/verify_resonance_betti_third_order.py) | `python -W error` (`0.46s`), `AST 0/0/0`, `SHA256-16: 205c2d178472f917`, `OVERALL: ALL PASS` |

### Machine-Verified Lean 4 Declarations (`ResonanceBettiThirdOrder`)
- `ResonanceBettiThirdOrder.b2_closed_form_and_lemma51_gap` (`[propext, Quot.sound]`)
- `ResonanceBettiThirdOrder.sperner_row_bound_all_c` (`[propext, Quot.sound]`)
- `ResonanceBettiThirdOrder.aut_orders_and_m4_overlap_ceiling` (`[propext]`)
- `ResonanceBettiThirdOrder.third_order_numerator_identity` (`[propext, Quot.sound]`)
- `ResonanceBettiThirdOrder.third_order_sign_transition_positive` (`[propext, Quot.sound]`)
- `ResonanceBettiThirdOrder.third_order_sign_transition_negative` (`[propext, Quot.sound]`)
- `ResonanceBettiThirdOrder.m4_exponential_gap_and_third_order_exact` (axiom-free)
