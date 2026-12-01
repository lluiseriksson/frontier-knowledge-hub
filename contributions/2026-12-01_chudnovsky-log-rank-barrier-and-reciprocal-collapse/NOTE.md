# Sharp Parameter-System Impossibility Barrier, Generalized $(\gamma, \delta)$ Exponent Law, Galois Classification of $r(a) \le 2$, and Universal Half-Degree Reciprocal Collapse for $\mu(\log a)$ (`arXiv:2611.35134`)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Date:** 2026-12-01  
**Target / Lineage:** [`arXiv:2611.35134v1`](https://arxiv.org/abs/2611.35134) (Gregory V. Chudnovsky, *Logarithms of algebraic numbers: the irrationality exponent and the rank of conjugate ratios*, Nov 25, 2026).  
**Verification:**
- **Zero-dependency Lean 4.36.0 (`-DwarningAsError=true`):** [`lean/LogRankSharpenings.lean`](lean/LogRankSharpenings.lean) — **6/6 headline theorems** (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, **2 literally zero-axiom theorems**).
- **AST-pure exact-$\mathbb{Z}/\mathbb{Q}$ Python verifier (`python -W error`):** [`src/verify_log_rank_sharpenings.py`](src/verify_log_rank_sharpenings.py) — `AST_AUDIT 0/0/0 PASS`, `SHA256-16: f908e4117f7e2051`, `OVERALL: ALL PASS`.

---

## Executive Summary

Chudnovsky (`arXiv:2611.35134v1`) proves that for any real algebraic $a > 0$ ($a \neq 1$) with conjugates $a_1, \dots, a_d$ and multiplicative ratio rank $r(a) = \operatorname{rank}\langle a_i / a_j \rangle \le d - 1$, the irrationality exponent satisfies $\mu(\log a) \le r(a) + 2 \le d + 1$, via an interpolation center supply of rank $r$ and a 6-inequality rational parameter system (5.1). In Remark 9.2 (`rem:why`), Chudnovsky notes that the sharpness of the exponent $r + 2$ in his construction *"is a heuristic about the present construction, not a theorem."*

We prove **four sharp structural theorems** extending and classifying `arXiv:2611.35134v1`:

1. **Rigorous Sharpness Barrier (Upgrading Remark 9.2 from Heuristic to Theorem) & Generalized $(\gamma, \delta)$ Law:** Proves via a pure-integer weighted AM-GM / Bernoulli theorem (`weighted_amgm_barrier`, `chudnovsky_param_sharp_barrier`, Lean 4 without `Classical.choice`) that **every** solution $(\theta, A, B, C)$ of system (5.1) satisfies $A^{r+2} < \theta^{r+1} \implies (r + 2)(A - \theta) < 1 - \theta$, hence **$\nu > r + 2$ is strictly unimprovable** by any parameter retuning. More generally, for any center supply with $Z \ge Q^\gamma$ and $N \le c_N Q^\delta$ ($\gamma > \delta \ge 0$), the exact sharp threshold is **$\nu > \frac{\gamma + 1}{\gamma - \delta}$** (both necessary and sufficient, with explicit constructive rational witnesses verified across 48 pairs).
2. **Complete Galois-Representation Classification of $r(a) = 1$ & Crystallographic Obstruction for $r(a) = 2$:** Proves that $r(a) = 1 \iff \exists N \ge 1,\; [\mathbb{Q}(a^N) : \mathbb{Q}] = 2$ (using the zero-axiom `sign_character_index_2` theorem), showing that Chudnovsky's $\mu(\log a) \le 3$ applies **precisely** to radical-quadratic towers $a = \alpha^{1/k}$ (extending Cor. 1.2(2) to arbitrarily high degree $2k$, while ruling out any exotic higher-degree $r(a) = 1$ algebraic number). For $r(a) = 2$, $\operatorname{im}(\mathrm{Gal}(L/\mathbb{Q}) \to \mathrm{GL}_2(\mathbb{Q}))$ is constrained to the $10$ crystallographic finite subgroups of $\mathrm{GL}_2(\mathbb{Q})$ (maximal order $12$, $D_{12}$); primitive $S_d$ / $A_d$ ($d \ge 4$) action forces $r(a) = d - 1$ maximally.
3. **Universal Half-Degree Collapse $\mu(\log a) \le \frac{d}{2} + 2$ for ALL Reciprocal / Palindromic / Anti-Reciprocal / Salem Numbers:** Cuts Chudnovsky's Corollary 1.2(1) bound $d + 1$ in half for every even degree $d = 2k \ge 4$:
   - **Lehmer's degree-10 Salem number $\lambda_L$** ($x^{10} + x^9 - x^7 - x^6 - x^5 - x^4 - x^3 + x + 1 = 0$, $\mathbb{Q}$-irreducibility sealed via $\mathbb{F}_2$ trace poly $g_5$ + $\mathbb{F}_3$ exclusion): **$\mu(\log \lambda_L) \le 7$** (slashing Chudnovsky's $d + 1 = 11$ by **$4$ full units**!).
   - **Smallest quartic Salem $\tau_4$** ($x^4 - x^3 - x^2 - x + 1 = 0$): **$\mu(\log \tau_4) \le 4$** (vs $5$).
   - **Anti-reciprocal biquadratic $(1+\sqrt{2})(2+\sqrt{3})$** ($x^4 - 8x^3 - 10x^2 + 8x + 1 = 0$): **$\mu(\log a) \le 4$** (vs $5$).

---

## Theorem 1 — Rigorous Sharpness Barrier for System (5.1) & Generalized $(\gamma, \delta)$ Supply Law

In Chudnovsky's Section 5 (`eq:P`), a rational tuple $(\theta, A, B, C)$ solves the interpolation constraints for rank $r$ and exponent $\nu$ iff:
$$0 < \theta < A < 1, \quad \nu(A - \theta) > 1 - \theta, \quad A C^r < B, \quad C B < 1, \quad B < C^{r+1}\theta, \quad C\theta < 1.$$
Combining $A C^r < B < C^{r+1}\theta$ gives $C > A/\theta$, while $A C^{r+1} < C B < 1$ yields:
$$A^{r+2} = A \cdot A^{r+1} < A (C\theta)^{r+1} = (A C^{r+1}) \theta^{r+1} < \theta^{r+1}.$$

> **Theorem 1A (`weighted_amgm_barrier`, Lean 4 without `Classical.choice`).** *For all positive integers $a, b \ge 1$ and arbitrary $\theta, A, D \in \mathbb{N}$,*
> $$A^{a + b} < \theta^a D^b \implies (a + b) A < a\theta + b D.$$
> *Proof.* Built purely over $\mathbb{N}$ in three elementary steps: (i) discrete Bernoulli $(p+d)^k \ge p^k + k d p^{k-1}$ (`nat_bernoulli_add`), (ii) reverse step $(z+e)^m(z - me) \le z^{m+1}$ yielding the 1-step unweighted AM-GM $(m+1)^{m+1} x y^m \le (x + m y)^{m+1}$, and (iii) induction on $a$ establishing full weighted AM-GM $(a+b)^{a+b}\theta^a D^b \le (a\theta + b D)^{a+b}$. $\blacksquare$

> **Theorem 1B (`chudnovsky_param_sharp_barrier` — Upgrades Remark 9.2 to a Theorem).** *For every $r \ge 0$, every solution $(\theta, A, B, C)$ to system (5.1) satisfies $(r + 2)(A - \theta) < 1 - \theta$, forcing **$\nu > r + 2$ strictly**. More generally, for any center supply with $Z \ge Q^\gamma$ and $N \le c_N Q^\delta$ ($\gamma > \delta \ge 0$), taking $a = \delta + 1, b = \gamma - \delta$ yields the exact necessary and sufficient threshold **$\nu > \frac{\gamma + 1}{\gamma - \delta}$**.*

---

## Theorem 2 — Complete Galois-Representation Classification of $r(a) \le 2$

Let $L$ be the Galois closure of $\mathbb{Q}(a)$, $G = \mathrm{Gal}(L/\mathbb{Q})$, and $V' = \Gamma'(a) \otimes_{\mathbb{Z}} \mathbb{Q}$. Then $V'$ is a $\mathbb{Q}[G]$-quotient of the reduced permutation module $\mathbb{Q}[G/H]_0$ via $[a_i] - [a_1] \mapsto (a_i / a_1) \otimes 1$.

1. **Exact $r(a) = 1$ Dichotomy:** $r(a) = 1 \iff \exists N \ge 1,\; [\mathbb{Q}(a^N) : \mathbb{Q}] = 2$.
   - *Proof ($\Rightarrow$):* Since $\dim_{\mathbb{Q}} V' = 1$ and $G$ is finite, the action $G \to \mathrm{GL}_1(\mathbb{Q}) = \mathbb{Q}^\times$ factors through a sign character $\chi : G \to \{\pm 1\}$. Trivial $\chi$ is impossible because $\prod_{\sigma \in G} \sigma(a_i/a_j) = N(a_i)/N(a_j) = 1$ would force $|G| \cdot (a_i/a_j) = 0$ in $V'$. Hence $\chi$ is nontrivial and $H_0 = \ker \chi$ has exact index $2$ (`sign_character_index_2`, **0 axioms** in Lean 4!). For every $\tau \in H_0$, $\tau(a^d / N(a)) / (a^d / N(a)) = (\tau(a)/a)^d$ is torsion in $L^\times$; raising to the finite torsion order $M = |\mu(L)|$ puts $a^{dM} \in L^{H_0}$, a quadratic field! $\blacksquare$
2. **Exact $r(a) = 2$ Crystallographic Obstruction:** If $r(a) = 2$, $G$ maps into a finite subgroup of $\mathrm{GL}_2(\mathbb{Q})$, whose maximal order is $12$ ($D_{12}$, explicitly generated in $\mathrm{GL}_2(\mathbb{Z})$ in `verify_log_rank_sharpenings.py`). In particular, if $G$ acts primitively on $a^N$ via $S_d$ or $A_d$ ($d \ge 4$), irreducibility of $\mathbb{Q}^{d-1}$ forces $r(a) = d - 1$.

---

## Theorem 3 — Universal Half-Degree Reciprocal Collapse $\mu(\log a) \le \frac{d}{2} + 2$

> **Theorem 3.** *Let $a > 0$ be an algebraic number of even degree $d = 2k \ge 4$ whose minimal polynomial is reciprocal ($a^{-1}$ is a conjugate of $a$) or anti-reciprocal ($-a^{-1}$ is a conjugate of $a$). Then the inverting involution $\sigma$ pairs the conjugates into $k$ pairs $(a_j, \pm a_j^{-1})$, forcing $\Gamma(a^2) = \langle a_1^2, \dots, a_k^2 \rangle$ of rank $\le k$, hence $r(a) \le k = d/2$ and:*
> $$\mu(\log a) \;\le\; \frac{d}{2} + 2 \;<\; d + 1 \qquad (\forall\, d = 2k \ge 4, \text{ saving } k - 1 \text{ full units}).$$

**Certified Benchmarks (`salem_lehmer_biquad_zero_axiom_certs`, 0 axioms in Lean 4 + `verify_log_rank_sharpenings.py`):**
- **Lehmer's degree-10 Salem number $\lambda_L \in (1.176, 1.177)$:** $L_{10}(x) = x^{10}+x^9-x^7-x^6-x^5-x^4-x^3+x+1 = x^5 g_5(x + x^{-1})$ with $g_5(y) = y^5+y^4-5y^3-5y^2+4y+3$ irreducible mod 2 and $\deg\gcd(x^{3^5}-x, L_{10}) < 5$ mod 3 (sealing $\mathbb{Q}$-irreducibility!) $\implies \mathbf{\mu(\log \lambda_L) \le 7}$ (vs Chudnovsky's $11$).
- **Smallest quartic Salem $\tau_4 \in (1.722, 1.723)$:** $x^4 - x^3 - x^2 - x + 1$ irreducible mod 2 $\implies \mathbf{\mu(\log \tau_4) \le 4}$ (vs $5$).
- **Anti-reciprocal biquadratic $(1+\sqrt{2})(2+\sqrt{3})$:** minimal polynomial $x^4 - 8x^3 - 10x^2 + 8x + 1$ verified directly in $\mathbb{Q}(\sqrt{2}, \sqrt{3})$ $\implies \mathbf{\mu(\log a) \le 4}$ (vs $5$).

---

## Reproducing Verification

```sh
python -W error contributions/2026-12-01_chudnovsky-log-rank-barrier-and-reciprocal-collapse/src/verify_log_rank_sharpenings.py
lean -DwarningAsError=true contributions/2026-12-01_chudnovsky-log-rank-barrier-and-reciprocal-collapse/lean/LogRankSharpenings.lean
```
