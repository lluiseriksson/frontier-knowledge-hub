# Universal $\mathrm{SU}(m)^3$ Molien–Weyl Pole-Gap Theorem, Exact Asymptotic Exponent $\mu_m = m^3 - 3m^2 + 2$, Closed Cartan-Integral Constant $c_m$, and Exact $m = 3$ Two-Class Decomposition for Rectangular Kronecker Coefficients

- **Date:** `2026-11-30`
- **Author:** Lluis Eriksson (Frontier Research Lab — MSI `knowledge-scout`, `editor@airr.science`)
- **Primary Source Extended:** Peter Bürgisser & Christian Ikenmeyer, *"Fundamental invariants of orbit closures"*, `arXiv:1511.02927v2` (*J. Algebra* 477, 2017, pp. 390–434), §4.1 (Thm. 4.1) & §4.4 (Problem `L2398` / Problem 5.20 on $k_m(\delta) \sim c_m \delta^{\mu_m}$, Remark `L2404–2407`, Problems `pr:kmd-pos` & `pr:kmd-holes`).
- **Companion Audit:** `kolinhuang0427/open-math-results/targets/burgisser-1511.02927-kronecker-monoid-holes` (asymptotic `pr:kmd-pos` $e'(m) = \sqrt{m} + O(m^{1/3})$ via steepest descent; leaves Problem 5.20 / `L2398` untouched).
- **Cross-Repo Bridges:**
  - `lluiseriksson/asymptotic-spectrum-sharp-spanning-and-poly-mult` & `lluiseriksson/asymptotic-spectrum-geometry-certificates`
  - `lluiseriksson/permanent-hamiltonian-certificates` & `lluiseriksson/openai-valiant-hierarchy-grids-certificates`
  - `lluiseriksson/submodular-base-polytope-geometry` & `lluiseriksson/polytope-diameter-certificates`

---

## Executive Summary of Main Results

Bürgisser & Ikenmeyer (`arXiv:1511.02927v2`, §4.4, `L2398–2402`, *J. Algebra* 477 Problem 5.20) pose:

> *"Determine the asymptotic growth of $k_m$. More specifically, find $c_m$ and $\mu_m$ such that $k_m(\delta) \sim c_m \delta^{\mu_m}$ for $\delta \to \infty$."*

where $k_m(\delta) := k(m \times \delta, m \times \delta, m \times \delta) = \dim \mathcal{O}((\mathbb{C}^m)^{\otimes 3})^{\mathrm{SL}_m^3}_{m\delta}$. We resolve the exact exponent, prove a universal pole-order gap separating $m \ge 4$ from $m = 3$, derive the exact Cartan-integral formula for $c_m$, evaluate the exact $m = 3$ two-class decomposition (correcting a shift typo in `1511.02927` L2407), and formalize the algebraic/combinatorial core in zero-dependency Lean 4.36.0:

1. **Theorem 1 (Universal $\mathrm{SU}(m)^3$ Molien–Weyl Pole-Gap Theorem):**
   For any $m \ge 3$ and any $g = (g_1, g_2, g_3) \in \mathrm{SU}(m)^3$ whose distinct eigenvalues have multiplicity partitions $(a_i), (b_j), (c_k)$ with $A = \sum a_i^2, B = \sum b_j^2, C = \sum c_k^2$, the $1$-eigenspace $V^g = \{w \in (\mathbb{C}^m)^{\otimes 3} : (g_1 \otimes g_2 \otimes g_3)w = w\}$ and centralizer $Z_G(g)$ satisfy the elementary Cauchy–Schwarz + AM–GM bound
   $$\dim V^g \le m (ABC)^{1/3} \le \frac{m}{3}(A + B + C).$$
   Consequently, the pole order $P(g) := \dim V^g - \dim Z_G(g) = \dim V^g - (A + B + C - 3)$ satisfies, relative to $P(1) = m^3 - 3m^2 + 3$,
   $$P(1) - P(g) \ge \frac{m - 3}{3}\bigl(3m^2 - (A + B + C)\bigr).$$
   - **For every $m \ge 4$ and every $g \notin K$** (where $K = \{(\omega_1 I, \omega_2 I, \omega_3 I) \in \mathrm{SU}(m)^3 : \omega_1\omega_2\omega_3 = 1\}$, $|K| = m^2$), at least one $g_r$ is non-scalar ($A \le (m-1)^2 + 1$), giving the **strict universal pole gap**
     $$P(1) - P(g) \ge \frac{2(m - 3)(m - 1)}{3} > 0 \qquad (\forall\, m \ge 4,\; g \notin K).$$
   - **Exact $m = 3$ Equality Classification:** At $m = 3$, $\frac{m - 3}{3} = 0$, and $P(g) = P(1) = 3$ holds **if and only if** either $g \in K$ ($9$ scalar elements) or $g$ lies in the **unique** non-central conjugacy class $g^* \sim (\mathrm{diag}(1, \omega, \omega^2))^3$ (lifting the $8$ non-trivial elements of the Thrall–Chanler generic stabilizer $\mathbb{Z}_3^2 \le \mathrm{SL}_3^3/K$).

2. **Theorem 2 (Exact Asymptotic Exponent $\mu_m = m^3 - 3m^2 + 2$ & Closed Cartan-Integral Constant $c_m$):**
   For every $m \ge 3$, $k_m(\delta) \sim c_m \delta^{\mu_m}$ as $\delta \to \infty$ with **exact exponent** $\mu_m = m^3 - 3m^2 + 2$ (while $\mu_2 = 0$ with $k_2(2r) = 1, k_2(2r+1) = 0$). For every $m \ge 4$, Theorem 1 localizes the leading $\epsilon^{-(\mu_m + 1)}$ pole of the Molien–Weyl integral $H_m(e^{-\epsilon}) = \sum_{\delta \ge 0} k_m(\delta) e^{-m\delta\epsilon}$ exclusively to the $m^2$ points of $K$ and proves absolute $L^1$-convergence of the Cartan integral, giving
   $$c_m = \frac{m^{m^3 - 3m^2 + 5}}{(m^3 - 3m^2 + 2)!\,(m!)^3\,(2\pi)^{3(m-1)}} \int_{\mathbb{R}^{3(m-1)}} \frac{\Delta(\lambda^{(1)})^2 \Delta(\lambda^{(2)})^2 \Delta(\lambda^{(3)})^2}{\prod_{j,k,\ell=1}^m \bigl(1 - i(\lambda^{(1)}_j + \lambda^{(2)}_k + \lambda^{(3)}_\ell)\bigr)}\,\mathrm{d}\lambda > 0.$$
   Moreover, the integrand's radial peak scale $R_m^2 = \frac{3(m-1)}{m^2 - 3m + 3} \sim \frac{3}{m} \to 0$ quantifies the transition from the strongly non-Gaussian $m = 3$ regime ($R_3 = \sqrt{2}$) to the large-$m$ factorized traceless-GUE Mehta regime ($-\frac{m^2}{2}\sum_{r,j}(\lambda^{(r)}_j)^2$).

3. **Theorem 3 (Exact $m = 3$ Two-Class Decomposition $c_3 = \frac{1}{48}$, Exact $J_3 = 3^{-5}$, & Erratum to `1511.02927` L2407):**
   - At $m = 3$, the exact Poincaré series $H_3(t) = \frac{1}{(1-t^6)(1-t^9)(1-t^{12})}$ gives $\lim_{\epsilon \to 0^+} \epsilon^3 H_3(e^{-\epsilon}) = \frac{1}{648}$ ($c_3 = \frac{27}{2}\cdot\frac{1}{648} = \frac{1}{48}$).
   - Direct Schwinger parameterization of the unique non-central class $g^*$ reduces to the $3 \times 3$ pandiagonal magic-square $2$-simplex $\{x, y \ge 0, x + y \le S/3\}$ with exact $9 \times 9$ integer Jacobian $|\det(A)| = 81$, giving $I_3(g^*) = \frac{1}{9 \cdot 81} = \frac{1}{729} = \frac{8}{9}\cdot\frac{1}{648}$.
   - Subtracting yields the exact central-kernel contribution $I_3(K) = \frac{1}{648} - \frac{1}{729} = \frac{1}{5832} = \frac{1}{9}\cdot\frac{1}{648}$ (matching the $1 : 8$ identity vs. non-identity split of $\mathbb{Z}_3^2$!) and the **exact $6$-dimensional Cartan integral evaluation** $J_3 = \frac{216}{9}\cdot\frac{1}{5832} = \frac{1}{243} = 3^{-5}$.
   - **Erratum (`1511.02927` L2407):** The 12 quasipolynomials copied from OEIS A005044 evaluate $k_3(\delta - 3)$ rather than $k_3(\delta)$ (they give $0$ at $\delta = 0, 2$ instead of $k_3(0) = 1, k_3(2) = 1$); the exact formula is $k_3(\delta) = \mathrm{A005044}(\delta + 3) = [u^\delta]\frac{1}{(1-u^2)(1-u^3)(1-u^4)}$ for all $\delta \ge 0$.

4. **Theorem 4 (Exact Frobenius–Sylvester Monoid-Conductor Criterion for `pr:kmd-holes`):**
   If $d \ge 1$ and $k_m(\delta) > 0$ for every $\delta \in \{d, d+1, \dots, 2d-1\}$, then additive monoid closure ($\mathcal{E}'(m) + \mathcal{E}'(m) \subseteq \mathcal{E}'(m)$) implies $\{d, d+1, d+2, \dots\} \subseteq \mathcal{E}'(m)$ (zero holes $\ge d$). Formalized constructively in Lean 4.36.0 (`monoid_zero_holes_above_d`).

---

## 1. Proof of Theorem 1 (Universal Pole-Gap Inequality)

Let $g = (g_1, g_2, g_3) \in \mathrm{SU}(m)^3$, and let the distinct eigenvalues of $g_1, g_2, g_3$ be $\{\alpha_i\}, \{\beta_j\}, \{\gamma_k\}$ with positive integer multiplicities $(a_i), (b_j), (c_k)$ summing to $m$. Set $A = \sum_i a_i^2$, $B = \sum_j b_j^2$, $C = \sum_k c_k^2$. Then $\dim Z_{\mathrm{SU}(m)^3}(g) = (A - 1) + (B - 1) + (C - 1) = A + B + C - 3$.

For any fixed $i$, the map $j \mapsto k(i, j)$ sending $\beta_j$ to the unique index $k$ (if any) with $\gamma_k = (\alpha_i \beta_j)^{-1}$ is injective. By Cauchy–Schwarz,
$$\sum_{\beta_j \gamma_k = \alpha_i^{-1}} b_j c_k \le \left(\sum_j b_j^2\right)^{1/2} \left(\sum_k c_k^2\right)^{1/2} = \sqrt{BC}.$$
Summing over $i$ with weights $a_i$ ($\sum_i a_i = m$) gives $\dim V^g \le m\sqrt{BC}$. By cyclic symmetry, $\dim V^g \le m\sqrt{AC}$ and $\dim V^g \le m\sqrt{AB}$. Multiplying the three bounds and taking the cube root, then applying AM–GM,
$$\dim V^g \le m (ABC)^{1/3} \le \frac{m}{3}(A + B + C).$$
(In exact integer arithmetic: $27 (\dim V^g)^3 \le 27 m^3 ABC \le m^3 (A + B + C)^3$, hence $3\dim V^g \le m(A + B + C)$.)

Therefore, since $P(1) = m^3 - 3m^2 + 3$ and $P(g) = \dim V^g - (A + B + C - 3)$,
$$3\bigl(P(1) - P(g)\bigr) \ge 3m^3 - 9m^2 + 3(A+B+C) - m(A+B+C) = (m - 3)\bigl(3m^2 - (A + B + C)\bigr).$$
If $g \notin K$:
- Either all three $g_r$ are scalar ($\omega_r I_m$) with $\omega_1\omega_2\omega_3 \neq 1$, in which case $\dim V^g = 0$ and $P(1) - P(g) = m^3 > 0$;
- Or at least one $g_r$ has $\ge 2$ distinct eigenvalues, so its multiplicity sum is at most $(m - 1)^2 + 1^2 = m^2 - 2m + 2$ (strictly $m^2 - 2(m - 1)$ below $m^2$), giving $3m^2 - (A+B+C) \ge 2(m - 1)$ and hence
  $$P(1) - P(g) \ge \frac{2(m - 3)(m - 1)}{3} > 0 \qquad (\forall\, m \ge 4). \qquad \square$$

---

## 2. Verification Summary

- **Zero-Float Exact-$\mathbb{Q}$ Verifier (`src/verify_kronecker_asymptotics.py`):** AST-audited zero floats, zero `/`. Certifies: (1) Exact Cauchy–Schwarz + AM–GM pole-gap inequality exhaustively across all partition triples of $m = 3, 4, 5, 6$, confirming exact equality only at $m = 3$ for $(3)^3$ and $(1,1,1)^3$; (2) Exact $9 \times 9$ pandiagonal magic-square Jacobian $|\det(A)| = 81$, $I_3(g^*) = 1/729$, $I_3(K) = 1/5832$, $J_3 = 1/243$, and $c_3 = 1/48$; (3) Exact $k_3(\delta) = \mathrm{A005044}(\delta + 3)$ shift verification across $\delta = 0..60$ against $1/((1-u^2)(1-u^3)(1-u^4))$; (4) Exact radial peak scale $R_m^2 = 3(m-1)/(m^2-3m+3)$ and Frobenius–Sylvester monoid closure for $m = 3..12$.
- **Zero-Dependency Lean 4.36.0 Kernel (`lean/RectangularKroneckerAsymptotics.lean`):** Compiles with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, formalizing the exact cleared pole-gap inequality $3(P(1)-P(g)) \ge (m-3)(3m^2-(A+B+C))$, non-scalar bound $A \le m^2 - 2m + 2$, strict positive pole gap for all $m \ge 4$, $m = 3$ rational residue split $\frac{1}{729} + \frac{1}{5832} = \frac{1}{648}$ & $c_3 = \frac{1}{48}$, $k_3(\delta)$ shift verification, and the Frobenius–Sylvester zero-holes monoid theorem `monoid_zero_holes_above_d`!
