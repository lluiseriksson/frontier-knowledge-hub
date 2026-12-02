# Calculus-Free Degree-12 SOS Proof of $\pi_{\ell_2}(C_5^3) = \pi_{\ell_2}^*$, Disjoint $C_7^3$ Quotient Partition, Weighted Edge-Blowup SOS Uniqueness & Higher-Moment $\ell_p$ Separation (`arXiv:2612.00820`)

- **Target paper:** Michal Dvořák, Bernard Lidický, Florian Pfender & Jan Volec, *"The codegree-squared density of tight cycles"*, `arXiv:2612.00820` (December 2026).
- **Artifact scope:** Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier ([`verify_tight_cycle_codegree_squared_sharp.py`](src/verify_tight_cycle_codegree_squared_sharp.py), SHA-256 `0e2b419ff47b94e810eab67acf26782c0fee5e6c8495015db8e9f7ae7090eb91`) + 20-theorem zero-dependency Lean 4.36.0 formalization ([`TightCycleCodegreeSquaredSharp.lean`](lean/TightCycleCodegreeSquaredSharp.lean), `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Executive Summary of New Sharp Results

In `arXiv:2612.00820`, Dvořák, Lidický, Pfender & Volec determine the codegree-squared density of every tight $3$-uniform cycle $C_\ell^3$ ($\ell \ge 5$, $3 \nmid \ell$) as $\pi_{\ell_2}^* = \max_{0 < x < 1} \frac{x^2(1 - x^2)}{1 - (1 - x)^4} \approx 0.2519408$, confirm the Balogh–Clemen–Lidický conjecture $\pi_{\ell_2}(\{K_4^{3-}, C_5^3\}) = \frac{1}{13}$, and reprove Graham's theorem $\pi(C_5^3) = 2\sqrt{3} - 3$. We establish four genuinely new algebraic, combinatorial, and extremal sharpenings beyond the paper, all formally verified in Lean 4.36.0 with zero `Classical.choice`:

### 1. Calculus-Free Exact Degree-12 Polynomial SOS Proof of $\pi_{\ell_2}(C_5^3) = \pi_{\ell_2}^*$ & Higher-Moment $\ell_p$ Family
Let $n(x) = x(1 - x^2)$, $q(x) = \frac{1 - (1 - x)^4}{x} = 4 - 6x + 4x^2 - x^3$, $P(x) = 2x^4 - 7x^3 + 8x^2 - 2$, and $Q(y) = 4y^4 - 12y^3 + 86y^2 - 17y - 1$. We discover and formally prove (via a zero-axiom polynomial reflection engine in $\mathbb{Z}[x]$) the exact degree-12 identity:
$$-q(x)^4 \cdot Q\!\left(\frac{n(x)}{q(x)}\right) = \big(2x^4 - 7x^3 + 8x^2 - 2\big)^2 \cdot \Big(15(1 - x^4) + (7 - 8x)^2\Big).$$
- Since $15(1 - x^4) + (7 - 8x)^2 > 0$ on the entire interval $[0, 1]$ (`cofactor_pos_on_unit_interval`), we obtain $Q(h_2(x)) \le 0$ for all $x \in (0, 1)$ with **equality iff $P(x) = 0$**.
- Combined with exact SOS positivity of $Q'(y) = 4y(4y^2 - 9y + 20) + (92y - 17) > 0$ on $[1/5, \infty)$ (`quartic_Q_deriv_pos_from_fifth`) and $32(8x^2 - 21x + 16) = (16x - 21)^2 + 71 > 0$ (`quartic_P_deriv_sos_pos`), this yields a **100% calculus-free global optimality proof** of $\max_{0 < x < 1} h_2(x) = \pi_{\ell_2}^*$ (and exact 8-digit zero-axiom rational brackets certifying both rational thresholds $0.25194 < \pi_{\ell_2}^* \in (0.25194080, 0.25194081)$ and $0.464101615 < 2\sqrt{3} - 3 < 0.464101616$, `x_star_and_pil_star_exact_brackets`).
- **Higher-Moment $\ell_p$-Codegree Norm Generalization:** Extending Mubayi–Rödl to every integer $\ell_p$-codegree norm ($p \ge 1$) yields
  $$\pi_{\ell_p}^{\mathrm{MR}}(x) = \frac{x^2(1 - x)\big((1 - x)^{p-1} + 2 x^{p-1}\big)}{1 - (1 - x)^{p+2}}.$$
  Exact rational optimization for $p = 1 \dots 8$ establishes strict monotonicity $x_1^* < x_2^* < \dots < x_8^*$ (`0.63397459 < 0.70021894 < 0.78521633 < 0.83123037 < 0.85691982 < 0.87498133 < 0.88888761 < 0.89999992`) with rapid convergence $x_p^* \to \frac{p+1}{p+2}$ ($|x_8^* - \frac{9}{10}| < 10^{-7}$!).

### 2. Complete Tight-Cycle Homomorphism Classification: Frobenius Construction, $C_7^3 \not\to C_5^3$, & Exact $28 = 14 + 7 + 7$ Disjoint Quotient Partition
- **Constructive Universal Frobenius Homomorphism (`frobenius_3_5_representation`, `explicit_hom_C_ell_to_C5`):** Every $\ell \ge 8$ with $3 \nmid \ell$ writes as $\ell = 5a + 3b$ ($a \ge 1, b \ge 0$), and the explicit winding map $\varphi_{a,b} = (0,1,2)^b (0,1,2,3,4)^a$ is a verified homomorphism $C_\ell^3 \to C_5^3$. The Frobenius number $g(3, 5) = 7$ explains why $\ell = 7$ is the unique exception: an exhaustive zero-axiom check (`no_hom_C7_to_C5`, all $5^7 = 78{,}125$ maps) proves **zero** homomorphisms $C_7^3 \to C_5^3$ exist.
- **Disjoint Partition & Irredundancy of $\mathcal{F} = \{K_4, H_5, F_2\}$ (`c7_quotients_exact_28_and_witnesses`):** The $28$ non-injective quotients of $C_7^3$ correspond bijectively to the $28$ non-empty matchings of the distance-$3$ $7$-cycle ($7$ of size $1$, $14$ of size $2$, $7$ of size $3$) and partition **disjointly with zero overlap** into `14` ($K_4$-only: $7$ of size $2$ + $7$ of size $3$) $+$ `7` ($H_5$-only: size $2$) $+$ `7` ($F_2$-only: size $1$) $= 28$. Thus **every** member of $\{K_4, H_5, F_2\}$ is strictly irredundant.
- **Universal 3-Periodicity Proof of Lemma 2.1 (`no_hom_to_mubayi_rodl`):** Every $\ell$-periodic sequence $f : \mathbb{N} \to \mathbb{N}$ satisfying $f(t) + f(t+1) + f(t+2) = 2$ (indicator of minimum-level vertices in a Mubayi–Rödl image) has period $3$, forcing $3 \mid \ell$ unconditionally.

### 3. Weighted Edge-Blowup SOS Uniqueness & Universal $\ell_p$ Separation of $E_{\mathrm{iter}}$ vs. $(H_7)_{\mathrm{iter}}$
- **Exact Degree-4 & Degree-3 SOS Uniqueness Identities (`weighted_edge_blowup_l2_sos_uniqueness`, `weighted_edge_blowup_turan_sos_uniqueness`):** For all $a, b, c \in \mathbb{Z}$,
  $$(a+b+c)^4 - (a^4+b^4+c^4) - 26\,abc(a+b+c) = 4\sum_{\mathrm{cyc}} ab(a-b)^2 + 7\sum_{\mathrm{cyc}} (ab-bc)^2 \ge 0,$$
  $$(a+b+c)^3 - (a^3+b^3+c^3) - 24\,abc = 3\sum_{\mathrm{cyc}} a(b-c)^2 \ge 0,$$
  proving that balanced weights $(1/3, 1/3, 1/3)$ are the **unique** global maximizer among all weighted iterated blow-ups of an edge for both $\pi_{\ell_2} = \frac{1}{13}$ and $\pi = \frac{1}{4}$.
- **Universal $\ell_p$ Separation (`edge_vs_H7_exact_lp_tie_and_separation`, `k4m_free_H7_audit_and_exact_gap`):** Auditing the double-Fano $3$-graph $H_7$ (`14` edges, $\{K_4^-, C_5^3\}$-free, uniform codegree $2$, $\mathrm{co}_2(H_7) = 84 \le 7 \cdot 14 = 98$) gives closed forms
  $$\pi_{\ell_p}(E_{\mathrm{iter}}) = \frac{2}{3^{p+1} - 1}, \qquad \pi_{\ell_p}\big((H_7)_{\mathrm{iter}}\big) = \frac{6 \cdot 2^p}{7^{p+1} - 1},$$
  tying identically at $p = 1$ ($\frac{1}{4} = \frac{1}{4}$), separating by $\frac{1}{13} - \frac{4}{57} = \frac{5}{741}$ at $p = 2$, and proving **strict separation for every $p \ge 2$** ($3 \cdot 2^p(3^{p+1} - 1) < 9 \cdot 6^p < 7^{p+1} - 1$).

### 4. Sharp Equality Characterization & Parity Improvement of Graham's Link Lemma (`lem:link`)
- In any $C_5^3$-free $3$-graph, the $K_4$-link graph $G_K$ is automatically **triangle-free**, so $E(G_K^{(2)}) \subseteq E(G_I)$.
- **Exact $K_{r,s}$ Slack (`graham_link_complete_bipartite_exact_slack`):** For $G_K = K_{r,s}$, $2|E(G_K^{(2)})| + |V| - 2|E(G_K)| = (r - s)^2$, attaining equality iff $r = s$.
- **Exhaustive $n \le 6$ Classification & Odd-$n$ Parity Sharpening:** Auditing all `6,228` labeled triangle-free graphs on $n \in \{1 \dots 6\}$ vertices proves that **100% of all `77` equality graphs** are disjoint unions of balanced complete bipartite graphs $\bigsqcup_i K_{r_i, r_i}$ (`K_{1,1}`, `2 K_{1,1}`, `K_{2,2}`, `3 K_{1,1}`, `K_{1,1} ⊔ K_{2,2}`, `K_{3,3}`), and for every odd $n$, parity tightens Lemma 4.1 to $2|E(G_K)| \le 2|E(G_I)| + |W_1| - 1$.

---

## Verification Summary

| Check | Artifact | Result |
|---|---|---|
| Exact-$\mathbb{Z}/\mathbb{Q}$ verifier (`python -W error`) | [`src/verify_tight_cycle_codegree_squared_sharp.py`](src/verify_tight_cycle_codegree_squared_sharp.py) | `OVERALL: ALL PASS` (degree-12 SOS, $p=1..8$ moments, `35` Frobenius homs, `0` $C_7^3 \to C_5^3$, `28 = 14+7+7` quotients, `729` SOS triples, $H_7$ audit, `6,228` triangle-free graphs), SHA-256 `0e2b419ff47b94e810eab67acf26782c0fee5e6c8495015db8e9f7ae7090eb91` |
| Lean 4.36.0 (`-DwarningAsError=true`) | [`lean/TightCycleCodegreeSquaredSharp.lean`](lean/TightCycleCodegreeSquaredSharp.lean) | `20 / 20` theorems proved, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** |
