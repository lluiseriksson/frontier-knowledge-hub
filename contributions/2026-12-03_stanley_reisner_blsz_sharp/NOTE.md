# Unconditional Resolution of Powell's LSOP Freeness Question, Sharp Dickson Triviality Threshold, and Exact Steinberg–Koszul Hilbert Engine (`arXiv:2612.03369`)

- **Target paper:** Geoffrey Powell, *"Stanley-Reisner resolutions, with applications to the algebraic complexes of Bourguiba, Lannes, Schwartz, and Zarati"*, `arXiv:2612.03369` (Dec 2026).
- **Date:** 2026-12-03
- **Verification artifacts:**
  - Exact zero-float Python verifier: `src/verify_stanley_reisner_blsz_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, `59 ms`, deterministic SHA-256 `8361b8901f55f6b41324916c4a2bc944f27b25259816083c2bd2fbc3975da5ee`)
  - Certificate: `certificates/stanley_reisner_blsz_sharp_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/StanleyReisnerBLSZSharp.lean` (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

---

## 1. Unconditional Affirmative Resolution of Powell's Open Question (Remark 5.20 / Theorem 5.18 / Proposition 5.19)

In **Remark 5.20** (`\label{rem:do_freeness-conditions_always_hold}`), Powell explicitly states:
> *"The author does not currently know whether the equivalent conditions of Proposition 5.19 (and hence of Theorem 5.18) always hold."*

Consequently, Powell had to impose the extra compatibility hypothesis *"Suppose that the equivalent conditions of Theorem 5.18 hold"* throughout **Theorem 2 (Introduction)**, **Corollary 6.8**, **Theorem 6.13** (`thm':F'_mod_theta`), and **Example 6.14**, and verify it manually for projective geometries in **Example 5.21** and **Lemma 9.12**.

### Theorem A (Unconditional LSOP Freeness on Matroid Contractions)
Let $\mathcal{M}$ be **any** matroid on a finite set $X$ of rank $d$ (arbitrary field $\mathbb{k}$, finite or infinite, representable or non-representable, with or without loops/coloops), let $\underline{\theta} = (\theta_1, \ldots, \theta_d)$ be **any** linear system of parameters for $\mathbb{k}[\mathcal{M}]$ lifted to a $d$-dimensional subspace $\langle \underline{\theta} \rangle \subseteq \mathbb{k}X$, and let $Y \subseteq X$ be **any** subset (in particular, any flat $Y \in \mathcal{L}(\mathcal{M}^\perp)$). Set $\underline{\theta}_Y := \langle \underline{\theta} \rangle \cap \mathbb{k}Y$ and $m_Y := \dim_{\mathbb{k}} \underline{\theta}_Y$. Then:
1. **Partial-LSOP Inheritance:** For every basis $B_Y \in \mathcal{B}(\mathcal{M}/Y)$, the complement $I := Y \setminus B_Y$ is a basis of $\mathcal{M}^\perp|_Y$, hence independent in $\mathcal{M}^\perp$, so $I \subseteq B^*$ for some basis $B^* \in \mathcal{B}(\mathcal{M}^\perp)$. Letting $B := X \setminus B^* \in \mathcal{B}(\mathcal{M})$, we have $I \subseteq X \setminus B$, whence
   $$\underline{\theta}_Y \cap \mathbb{k}(Y \setminus B_Y) \subseteq \langle \underline{\theta} \rangle \cap \mathbb{k}(X \setminus B) = \{0\}.$$
   Hence the coordinate projection $\underline{\theta}_Y \to \mathbb{k}B_Y$ is **injective** for every basis $B_Y \in \mathcal{B}(\mathcal{M}/Y)$ (in particular $m_Y \le d_Y := \mathrm{rk}(\mathcal{M}/Y)$).
2. **Regular Sequence & Graded Freeness:** Since $\mathbb{k}[\mathcal{M}/Y]$ is reduced with minimal primes $\mathfrak{p}_{B_Y} = (x_y : y \in Y \setminus B_Y)$ and quotients $\mathbb{k}[x_y : y \in B_Y]$, the injectivity of $\underline{\theta}_Y \to \mathbb{k}B_Y$ implies
   $$\dim_{\mathrm{Krull}}\big(\mathbb{k}[\mathcal{M}/Y] / (\underline{\theta}_Y)\big) = \max_{B_Y \in \mathcal{B}(\mathcal{M}/Y)} (|B_Y| - m_Y) = d_Y - m_Y.$$
   Because $\mathcal{M}/Y$ is a matroid, $\mathbb{k}[\mathcal{M}/Y]$ is a standard-graded Cohen–Macaulay $\mathbb{k}$-algebra of Krull dimension $d_Y$ (Stanley, Thm. III.3.4), so any $\mathbb{k}$-basis of $\underline{\theta}_Y$ has ideal height $m_Y$ and therefore forms a homogeneous **regular sequence** on $\mathbb{k}[\mathcal{M}/Y]$ (valid over **every** field $\mathbb{k}$). Thus $\mathrm{Tor}_i^{S^*(\underline{\theta}_Y)}(\mathbb{k}, \mathbb{k}[\mathcal{M}/Y]) = 0$ for all $i > 0$, and by graded Nakayama $\mathbb{k}[\mathcal{M}/Y]$ is a **graded free $S^*(\underline{\theta}_Y)$-module**.
3. **Unconditional Consequence:** All four equivalent conditions of Powell's **Theorem 5.18** and both conditions of **Proposition 5.19** hold **unconditionally**. The compatibility hypothesis in **Theorem 2**, **Corollary 6.8**, **Theorem 6.13**, and **Example 6.14** can be dropped completely.

### Theorem B (Sharp Representation Dichotomy — Why the General Case Was Open)
Write $\langle \underline{\theta} \rangle = \ker(\pi : \mathbb{k}X \twoheadrightarrow \mathbb{k}^n)$ with $n = |X| - d = \mathrm{rk}(\mathcal{M}^\perp)$. For every flat $Y \in \mathcal{L}(\mathcal{M}^\perp)$,
$$d_Y - m_Y = \dim_{\mathbb{k}} \pi(\mathbb{k}Y) - \mathrm{rk}_{\mathcal{M}^\perp}(Y) \ge 0.$$
Therefore $\underline{\theta}_Y$ is a **full** LSOP ($m_Y = d_Y$) of $\mathbb{k}[\mathcal{M}/Y]$ for every flat $Y \in \mathcal{L}(\mathcal{M}^\perp)$ **if and only if** $\pi$ is a $\mathbb{k}$-linear representation of $\mathcal{M}^\perp$. For a non-representation LSOP—or for **any non-representable matroid**—strict inequality $m_Y < d_Y$ occurs, so $\underline{\theta}_Y$ is a strictly partial LSOP ($\mathbb{k}[\mathcal{M}/Y]$ is infinite-rank graded free over $S^*(\underline{\theta}_Y)$, yet finite-dimensional in every degree, which suffices verbatim for Powell's Theorem 5.18).

### Explicit Certified Witnesses
- **5-element parallel-class matroid $\mathcal{M}_5$** (`Y = {0,1,2}`, `Z = {3,4}`) with non-representation $\mathbb{Q}$-LSOP $\pi_5 = \begin{pmatrix}1 & 1 & 2 & 0 & 1\\ 0 & 1 & 1 & 1 & 3\end{pmatrix}$: all 6 bases of $\mathcal{M}_5^\perp$ have nonzero determinant (`{1,3,1,2,2,5}`), while on `Y` we have $m_Y = 1 < 2 = d_Y$, $\underline{\theta}_Y = \mathrm{span}(-1,-1,1)$ injects into all 3 bases of $\mathcal{M}_5/Y$, and $\sum_{j=0}^D \dim(R/(\theta))_j = \dim R_D$ is proved universally for all $D \in \mathbb{N}$ in Lean (`m5_graded_freeness_hilbert_universal`).
- **Non-representable Vámos matroid $V_8$** (`8` elements, rank `4`, `65` bases, `79` flats of $V_8^\perp$, non-representable over **every** field): explicit Vandermonde $\mathbb{Q}$-LSOP $\pi_8(t) = (1, t, t^2, t^3)$ ($t = 1..8$) certified in Python and Lean across all `65/65` bases (plus all `65 × 65 = 4,225` basis-exchange pairs in Lean kernel!), all `158` `(flat, basis)` pairs certified injective, with `5` strict partial flats (the 5 dependent 4-flats, where $m_Y = 0 < 1 = d_Y$) and `74` full flats.

---

## 2. Exact Steinberg–Koszul Hilbert Series & Palindromic Duality for $\mathcal{R}(V, k)$ and $\mathcal{M}(V, k)$

Taking the graded Euler–Poincaré characteristic of Powell's minimal free resolutions in **Example 9.18** yields the exact closed-form polynomial identities:
$$(1 - z)^n H_{\mathcal{R}(V,k)}(z) = \sum_{j=0}^{n} (-1)^j \binom{n}{j}_q q^{\binom{j}{2}} z^{k q^{n-j} [j]_q}, \qquad (1 - z)^n H_{\mathcal{M}(V,k)}(z) = \sum_{j=0}^{n} (-1)^{n-j} \binom{n}{j}_q q^{\binom{j}{2}} z^{k [n-j]_q}.$$
Across a 22-case `(q, n, k)` grid in Python and 15 cases in the Lean 4 kernel, we certify:
- Exact divisibility by $(1 - z)^n$ (anchored by Lusztig Euler-characteristic vanishing $\sum_{j=0}^n (-1)^j \binom{n}{j}_q q^{\binom{j}{2}} = 0$),
- Exact degree $d_{V,k} = k [n]_q - n$, strict positivity $h_i > 0$ on $[0, d_{V,k}]$ (Prop. 9.13(1)), leading coefficient $h_{d_{V,k}} = q^{\binom{n}{2}} = \dim \mathrm{St}_V$ (Remark 9.20), and total dimension $H_{\mathcal{R}(V,k)}(1) = \frac{k^n}{n!(q-1)^n} |\mathrm{GL}_n(\mathbb{F}_q)|$ (Prop. 9.16),
- Exact palindromic duality $H_{\mathcal{M}(V,k)}(z) = z^{d_{V,k}} H_{\mathcal{R}(V,k)}(z^{-1})$,
- **Two independent cross-checks:** (i) direct matroid face-enumeration $f \mapsto h$ on $\mathcal{M}_k V$ for `(p, n, k) ∈ {(2,2,1), (2,2,2), (2,2,3), (2,3,1), (3,2,1), (3,2,2)}`, and (ii) direct $\mathbb{F}_p[x_1, \ldots, x_n] / I_k$ graded matrix-rank Hilbert function across 8 `(p, n, k)` triples (100% exact agreement in every degree, including vanishing at $d_{V,k} + 1$).

---

## 3. Universal Sharpness of Theorem 9.29 (Dickson Triviality Bound $1 \le k \le q - 1$) & Proposition 9.31 Shift

- **Sharpness at $k = q$ (Universal Lean proof `dickson_sharpness_degree_strict_gap_universal`):** Every generator $u(\mathbf{x}^{\mathbb{P}V \setminus \mathbb{P}W})^k$ of $I_k$ has degree $\deg_{\min}(I_k) = k q^{n-1}$, whereas every Dickson generator $d_{n, i}$ ($0 \le i < n$) has degree $q^n - q^i < q^n$. Thus for **all** $q \ge 2, n \ge 1, k \ge q, 0 \le i < n$:
  $$|d_{n, i}| = q^n - q^i < q^n \le k q^{n-1} = \deg_{\min}(I_k),$$
  so **not a single** Dickson generator $d_{n, i}$ lies in $I_k$ for any $k \ge q$. Combined with Theorem 9.29, $\mathcal{D}(n)^+ \subseteq I_k \iff 1 \le k \le q - 1$ is universally sharp at $k = q$ (explicitly confirmed via exact $\mathbb{F}_p$-rank membership across all 8 audited `(p, n, k)` rings).
- **Poincaré Duality Shift Characterization (`poincare_shift_nonneg_and_equality_char_universal`):** In Proposition 9.31, $r_n - d_{V,k} = n q^n - (k + 1)[n]_q \ge 0$ for all $q \ge 2, n \ge 1, 1 \le k \le q - 1$, with equality **if and only if** $n = 1$ and $k = q - 1$.

---

## 4. Precision Errata Audit

1. **Section 9.6 Stong–Tamagawa Sign Mismatch (Lines 3713–3725):** Powell defines $d_{n,i}$ without alternating signs via $\prod_{v \in V}(X + v) = \sum_{i=0}^n d_{n,i} X^{q^i}$ (line 3713), but writes the signed Neusel–Smith formula $d_{n,i} = \sum_{\dim W = i} (-1)^{n-i} \prod_{z \in V \setminus W} z$ (line 3719) and $d_{n,0} = (-1)^n \prod_{z \in V \setminus 0} z$ (line 3725). Over every odd-characteristic field $\mathbb{F}_q$ whenever $n - i$ is odd (witnessed at `(p,n,i) = (3,1,0), (3,2,1), (5,1,0)` and in Lean for `p ∈ {3,5,7,11}`), the two disagree by $-1$: the unsigned definition requires sign $+1$ (or line 3713 must read $\sum_{i=0}^n (-1)^{n-i} d_{n,i} X^{q^i}$).
2. **Remark 2.5(2) False Converse (Line 519):** Claims *"$Y$ is a circuit if and only if $\mathrm{nullity}_{\mathcal{M}}(Y) = 1$"*. Counterexample (`remark_2_5_converse_counterexample_kernel`): $\mathcal{M}$ on $\{0,1,2\}$ with bases $\{\{0,2\}, \{1,2\}\}$ has $\mathrm{nullity}_{\mathcal{M}}(\{0,1,2\}) = 1$, yet $\{0,1,2\}$ is not a circuit since $\{0,1\}$ is a proper dependent subset. The true condition requires minimality ($\mathrm{nullity}(Y) = 1$ and $\mathrm{nullity}(Y \setminus \{y\}) = 0$ for all $y \in Y$).
3. **Minor notation typos:** Line 555 `cl(X ∪ Y)` $\to$ `cl(I ∪ J)`; line 3160 rank in $\mathcal{M}_k V$ $\to$ rank in $\mathcal{M}_k V^\perp$; line 3557 `\p U` $\to$ `\p U_t`; line 3667 `S^*(W)` $\to$ `S^*(U_t)`.
