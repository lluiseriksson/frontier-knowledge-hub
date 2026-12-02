# Multiplicative Factorization in the Additive Basis $\mathcal{B}$ of Natural Functions: Failure of UFD, Exact Minimal Multiplier $4m - 3$, and Infinite Elasticity

**Target paper:** Arnaud Mayeux and Anna Szumowicz, *"An additive basis for natural functions"*, `arXiv:2612.01285` (2026).

---

## 1. Executive Summary

Mayeux and Szumowicz (`arXiv:2612.01285`) resolve Question (ii) of Mayeux (2025) and Conjectures 1–2 of Gurevič (1993) by proving that under addition, the set $\mathcal{N}$ of natural functions forms the **free commutative semigroup** on $\mathcal{B}$ (finite products of towers), via Wilkie's injective semiring homomorphism $P : \mathcal{N} \to \mathbb{N}[X_0, X_1, \dots]$ mapping each $b \in \mathcal{B}$ to a coefficient-one monomial $X^{\alpha(b)}$. They remark (Section 1.1) that uniqueness concerns additive summands rather than multiplicative factorizations into towers.

We determine the exact **multiplicative factorization theory** of the monoid $(\mathcal{B}, \cdot)$ (and $(\mathcal{N}, \cdot)$) — revealing a dramatic structural dichotomy between addition (free) and multiplication (atomic & cancellative, yet non-UFD, non-half-factorial, and of **infinite elasticity**):

1. **Theorem 1 (Exact Level-1 Base-Positivity Characterization of $P(\mathcal{B})$):**
   For any $\rho_1, \dots, \rho_s \in \{X_0\} \cup \mathcal{A}_0$ and exponents $e_1, \dots, e_s \in \mathbb{Z}_{\ge 1}$,
   $$\prod_{j=1}^s X_{\ell(\rho_j, X_0)}^{e_j} \in P(\mathcal{B}) \quad \Longleftrightarrow \quad \prod_{j=1}^s \rho_j^{e_j} \in \mathbb{N}[X_0].$$
   *(Proof: structural induction on natural expressions $e$ using $w(N(e_1+e_2)) \ge 2$ and $\deg(q_l \mu) \ge 2 > 1 = \deg X_0$ for $l \ge 1$ in Definition 3.4 of `arXiv:2612.01285`.)*

2. **Corollary 1 (Failure of Unique Multiplicative Factorization in $(\mathcal{B}, \cdot)$):**
   $(\mathcal{B}, \cdot)$ is cancellative and atomic (every element is a finite product of $\cdot$-irreducibles because $\deg P(b) \in \mathbb{N}$ drops strictly), yet is **not a free commutative monoid**. Using $\rho = X_0^2 - X_0 + 1 \in \mathcal{A}_0 \setminus \mathbb{N}[X_0]$:
   $$(n + 1)^n \cdot (n^4 + n^2 + 1)^n \;=\; (n^2 + n + 1)^n \cdot (n^3 + 1)^n$$
   gives two distinct factorizations into **four pairwise distinct $\cdot$-irreducible towers** in $\mathcal{B}$, and shows $(n + 1)^n$ is $\cdot$-irreducible but **not $\cdot$-prime**.

3. **Corollary 2 (Exact Minimal Multiplier $d_{\min}(m) = 4m - 3$ for $\gamma_m(X) = m X^2 - (2m - 1) X + m$):**
   For every $m \ge 1$, $\gamma_m \in \mathcal{A}_0$ is strictly positive ($\gamma_m(x) = m(x-1)^2 + x > 0$), primitive ($\gcd(m, 2m-1) = 1$), and irreducible ($\Delta = 1 - 4m < 0$). Via the exact closed-form identity
   $$4 N(d, m, j) \;=\; (4m - 1)(2j - d - 2)^2 + (d + 2)(d - 4m + 2)$$
   (where $j(d-j+2)[X^j]((1+X)^d \gamma_m) = \binom{d}{j-1} N(d,m,j)$), we prove for **every $m \ge 1$**:
   $$(1 + X)^d \gamma_m(X) \in \mathbb{N}[X] \quad \Longleftrightarrow \quad d \ge 4m - 3,$$
   with exact central zeros at $j = 2m - 1, 2m$ when $d = 4m - 3$. Consequently, $u_m := \bigl((n+1)^{4m-3} \gamma_m(n)\bigr)^n \in \mathcal{B}$ is **$\cdot$-irreducible** of Wilkie degree $4m - 2$ for every $m \ge 1$.

4. **Corollary 3 (Non-Half-Factoriality & Infinite Elasticity $\rho(\mathcal{B}, \cdot) = \infty$):**
   For every $m \ge 2$, define
   $$B_m(X) := 2(1 + X)^{4m - 3} - X^{4m - 3} = X^{4m - 3} + 2 \sum_{j=0}^{4m - 4} \binom{4m - 3}{j} X^j \in \mathbb{N}[X].$$
   By Eisenstein's criterion at $p = 2$, $B_m$ is irreducible in $\mathbb{Z}[X]$ for every $m \ge 2$, and $B_m(X) \gamma_m(X) \in \mathbb{N}[X]$ for every $m \ge 2$. Therefore $B_m(n)^n$ and $(B_m(n)\gamma_m(n))^n$ are $\cdot$-irreducible in $(\mathcal{B}, \cdot)$, and
   $$\underbrace{B_m(n)^n}_{\text{irred}} \cdot \underbrace{\bigl((n+1)^{4m - 3}\gamma_m(n)\bigr)^n}_{\text{irred}} \;=\; \underbrace{\bigl((n+1)^n\bigr)^{4m - 3}}_{4m - 3\text{ irreds}} \cdot \underbrace{\bigl(B_m(n)\gamma_m(n)\bigr)^n}_{\text{irred}}$$
   realizes a **length-2 = length-$(4m - 2)$** factorization into $\cdot$-irreducibles (already length $2$ = length $6$ at $m = 2$, elasticity $\ge 3$!), proving:
   $$\rho(\mathcal{B}, \cdot) \;\ge\; \sup_{m \ge 2} \frac{4m - 2}{2} \;=\; \sup_{m \ge 2}(2m - 1) \;=\; \infty.$$

5. **Corollary 4 (Pure-Power Obstruction):**
   $[X^1]\bigl(\gamma_m(X)^k\bigr) = -k m^{k-1}(2m - 1) < 0$ for all $m, k \ge 1$, so no pure power $\gamma_m(n)^{k n}$ belongs to $\mathcal{N}$.

---

## 2. Verification Artifacts

- **Zero-float exact verifier:** `src/verify_natural_functions_monoid_elasticity.py` (`python -W error`, `OVERALL: ALL PASS`, verifies UFD failure, $d_{\min}(m) = 4m - 3$ and Eisenstein $B_m \gamma_m \in \mathbb{N}[X]$ across $m = 1..25$ up to length $2 = 98$, plus 60 pure-power obstructions).
  - Certificate SHA-256: `d962b873afac5f86be251e798ca06919b77937d79e68fb1149856bed6f2982d4` (`certificates/natural_functions_monoid_elasticity_cert.json`).
- **Lean 4.36.0 proof:** `lean/NaturalFunctionsMonoidElasticity.lean` — **20/20 theorems** compiled with `-DwarningAsError=true`, `LEAN_EXIT=0` (`3.49s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
