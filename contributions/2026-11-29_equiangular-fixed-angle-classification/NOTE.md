# Complete Positive-Slope Classification of Real Equiangular Tight Frames, Five New Fixed-Angle Line Families, and Sharp Threshold Compression for `arXiv:2611.34855v1`

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Contact:** `editor@airr.science`  
**Date:** 2026-11-29  
**Target References:**
- V. Djaljapayan, Z.-Q. Liao, W.-H. Yu (with OpenAI GPT-6), *Real equiangular lines in dimensions 18–20 and sharp fixed-angle bounds*, [`arXiv:2611.34855v1`](https://arxiv.org/abs/2611.34855v1) (Nov 25, 2026; code: [`Wideep886/Equiangular_Lines_Maxima`](https://github.com/Wideep886/Equiangular_Lines_Maxima)).
- B. Bukh, C. Cox, *Nearly orthogonal vectors and small antipodal spherical codes*, Israel J. Math. **238** (2020), [`arXiv:1803.02949`](https://arxiv.org/abs/1803.02949).
- L. Eriksson, [`lluiseriksson/frame-erasure-grassmannian-geometry`](https://github.com/lluiseriksson/frame-erasure-grassmannian-geometry) (`ARR-2026-42N6AAZPF18FF9EB`).

**License:** CC-BY-4.0 (text); MIT (Lean 4 formalization and Python verifier).  
**AI Assistance Disclosure:** Synthesized, formally verified in Lean 4.36.0, and certificate-checked with Google Antigravity under Lluis Eriksson's Frontier Research Lab protocol.

---

## Executive Summary

In Section 5.1 of [`arXiv:2611.34855v1`](https://arxiv.org/abs/2611.34855v1), Djaljapayan, Liao, and Yu combine repeated Seidel-block circulant perturbations with the Bukh–Cox coherence bound to establish exact fixed-angle equiangular line counts $N_{1/q}(d) = d + k$ on linear-width intervals of consecutive dimensions for **two** seeds: $k = 7$ (odd $q \ge 319$) and $k = 23$ (odd $q \ge 5599$).

We establish a **complete classification and sharp extension** of this framework:

1. **Exact ETF Slope Cancellation & Complete Positive-Slope Classification (Theorem 1):** For every real equiangular tight frame (ETF) with parameters $(k, M, a)$ ($a \ge 2$, $a \le k \le a^2 - 2$, $M = \frac{k(a^2 - 1)}{a^2 - k}$, $b = 1 + \frac{a(k - 1)}{a^2 - k}$), the block-density ratio cancels identically to
   $$\frac{M}{b} = \frac{k(a + 1)}{a + k}.$$
   Comparing against the Bukh–Cox inverse coherence slope $L_k = \frac{(k+1)(k+2)}{k\sqrt{k+3} + 2}$ proves:
   - **Exact Gerzon-Boundary Identities ($\forall a \ge 3$):** At $k = a^2 - 3$, $L_{a^2-3} = \frac{(a^2-2)(a+1)}{(a-1)(a+2)} \in \mathbb{Q}$ with exact gap $L_{a^2-3} - \frac{M}{b} = \frac{a(a+1)}{(a-1)(a+2)(a^2+a-3)} > 0$. At $k = a^2 - 2$, $\left.\frac{M}{b}\right|_{k=a^2-2} \equiv L_{a^2-3} < L_{a^2-2}$ identically.
   - **Complete Impossibility Barrier ($\forall a \ge 5$):** For EVERY $a \ge 5$ and EVERY $a \le k \le a^2 - 4$, $L_k < \frac{k(a+1)}{a+k}$ **strictly**. Hence for all $a \ge 5$, **only** the two Gerzon-extremal families $k \in \{a^2 - 3, a^2 - 2\}$ yield positive-slope intervals.
   - **Complete Enumeration of Known Realized Seeds:** Together with small $a \in \{2, 3\}$ (and none for $a = 4$ by Neumann's theorem), **all seven** constructively realized positive-slope real ETF seeds are $k \in \{2, 3, 5, 6, 7, 22, 23\}$ — five of which ($k = 2, 3, 5, 6, 22$) were missed by Djaljapayan–Liao–Yu (2026).
2. **Exact Alternating-Character Eigenvalue Lemma & Rational-Safe Upper Endpoint (Theorem 2):**
   - For every even $t \ge 2$ and every $0 \le r < t$, the $r$-regular circulant graph $A = \operatorname{Circ}_t(\pm 1, \dots, \pm\lfloor r/2\rfloor, [t/2 \text{ if } r \text{ odd}])$ has alternating-character eigenvalue
     $$\lambda_A(z) = 2\sum_{s=1}^{\lfloor r/2\rfloor}(-1)^s + \mathbf{1}_{r\text{ odd}}(-1)^{t/2} \in \{-3, -2, -1, 0, +1\},$$
     **independent of $r$ and $b$** (replacing the crude $\|A\| \le r$ bound that lost $2r = O(b)$ in `arXiv:2611.34855v1`), giving $\lambda_z = Q + 2\lambda_A(z) \ge Q - 6$ universally.
   - Replacing $\lfloor L_k Q \rfloor - k - 1$ with $d_+ := \lceil L_k Q \rceil - k - 2$ removes the irrationality assumption on $L_k Q$, making the Bukh–Cox upper bound valid unconditionally for the rational-slope seeds $k = 6$ ($L_6 = 14/5$) and $k = 22$ ($L_{22} = 69/14$).
3. **Five New Exact Fixed-Angle Families & Sharpened Thresholds on $k = 7, 23$ (Theorem 3):** For every seed $k \in \{2, 3, 5, 6, 7, 22, 23\}$, every odd $q \ge q_0(k)$, and every integer $d \in [d_-, d_+]$ ($Q = q+1$, $t = 2\lceil Q/(2b)\rceil$, $d_- = Mt - k$, $d_+ = \lceil L_k Q \rceil - k - 2$),
   $$N_{1/q}(d) = d + k,$$
   with certified sharp thresholds:

| Excess $k$ | Seed ETF ($M, a, b$) | Realization | Slope $L_k - M/b$ | First Hit $(q, d_-, d_+)$ | Exact Sharp $q_0(k)$ | Improvement vs. `2611.34855v1` |
|---:|---|---|---:|---|---:|---|
| **$2$** | $(3, 2, 2)$ | Regular 2-simplex | $+0.35410$ | $(3, 4, 4)$ | **$q \ge 11$** | **New family** |
| **$3$** | $(4, 3, 2)$ | Regular tetrahedron | $+0.13939$ | $(7, 13, 13)$ | **$q \ge 35$** | **New family** |
| **$5$** | $(10, 3, 4)$ | Petersen / $C_{10}$ | $+0.10189$ | $(15, 35, 35)$ | **$q \ge 155$** | **New family** |
| **$6$** | $(16, 3, 6)$ | Clebsch / $D_5$ half-cube | $+2/15 = +0.13333$ | $(11, 26, 26)$ | **$q \ge 207$** | **New family (rational $L_6 = 14/5$)** |
| **$7$** | $(28, 3, 10)$ | $E_7$ / $\binom{8}{2}$ | $+0.18310$ | $(19, 49, 51)$ | **$q \ge 263$** | **Slashes $319 \to 263$ ($-56$)** |
| **$22$** | $(176, 5, 36)$ | Higman–Sims / 22D Leech | $+5/126 = +0.03968$ | $(71, 330, 331)$ | **$q \ge 8643$** | **New family (rational $L_{22} = 69/14$)** |
| **$23$** | $(276, 5, 56)$ | 23D Leech | $+0.10172$ | $(109, 529, 529)$ | **$q \ge 5267$** | **Slashes $5599 \to 5267$ ($-332$)** |

---

## 1. Proof of Theorem 1 (Exact Slope Cancellation & Positive-Slope Classification)

For any non-degenerate real ETF of $M$ lines in $\mathbb{R}^k$ with common cosine $1/a$ ($a \ge 2$), equality in the Welch/Gerzon bound forces $M = \frac{k(a^2 - 1)}{a^2 - k}$ ($a \le k \le a^2 - 2$). Its Seidel matrix $S$ has spectrum $\{(b - 1)^k, (-a)^{M-k}\}$ where $b - 1 = \frac{aM}{k} - a = \frac{a(k-1)}{a^2 - k}$, so
$$(a^2 - k) b = (a^2 - k) + a(k - 1) = (a - 1)(a + k), \qquad (a^2 - k) M = k(a - 1)(a + 1).$$
Canceling $(a - 1)(a^2 - k) > 0$ yields $\frac{M}{b} = \frac{k(a + 1)}{a + k}$.

### Gerzon-Boundary Identities ($a \ge 3$)
- At $k = a^2 - 3$: $\sqrt{k + 3} = a \in \mathbb{Z}$, and $a(a^2 - 3) + 2 = (a - 1)^2(a + 2)$, hence
  $$L_{a^2 - 3} = \frac{(a^2 - 2)(a^2 - 1)}{(a - 1)^2(a + 2)} = \frac{(a^2 - 2)(a + 1)}{(a - 1)(a + 2)} \in \mathbb{Q}.$$
  Subtracting $\frac{M}{b} = \frac{(a^2 - 3)(a + 1)}{a^2 + a - 3}$ gives numerator $(a+1)\bigl[(a^2-2)(a^2+a-3) - (a^2-3)(a-1)(a+2)\bigr] = a(a+1) > 0$.
- At $k = a^2 - 2$: $a + k = a^2 + a - 2 = (a - 1)(a + 2)$, so $\left.\frac{M}{b}\right|_{k=a^2-2} = L_{a^2-3}$ identically, and $\sqrt{a^2 + 1} < a + \frac{1}{2a}$ yields $L_{a^2 - 2} > L_{a^2 - 3}$.

### Complete Impossibility Barrier ($a \ge 5$, $a \le k \le a^2 - 4$)
The inequality $L_k < \frac{k(a+1)}{a+k}$ is equivalent to $P(k, a) := k^4(a+1)^2(k+3) - \bigl((k^2+k+2)a + k^2(k+3)\bigr)^2 > 0$. Exact polynomial factorization gives
$$P(k, a) = (k + 2) \cdot Q(k, a), \qquad Q(k, a) = a^2(k^4 - 2k^2 - k - 2) - 2ak^2(k+3) - k^4(k+3).$$
We prove $Q(k, a) > 0$ unconditionally in zero-dependency Lean 4 (`core_Q_pos`, `complete_etf_impossibility_barrier`) via three elementary regimes:
1. $5 \le k \le 21$: monotonicity in $a \ge 5$ reduces to $Q(k, 5) > 0$ (verified finitely).
2. $k \ge 22$ and $a^2 \ge 2k$: $k^4(a^2 - k - 3)$ dominates $2ak^2(k+3) + a^2(2k^2+k+2)$ via $a \le k$ and $a^2 \ge 44$.
3. $k \ge 22$ and $k + 4 \le a^2 < 2k$: squaring reduces to $8(k+3)^2 < k(k-5)^2$, which for $k = 22 + s$ equals $s^3 + 48s^2 + 637s + 1358 > 0$. $\square$

---

## 2. Proof of Theorems 2 & 3 (Circulant Eigenvalue, Rational-Safe Upper Bound, & All 7 Sharp Thresholds)

1. **Block-Circulant Construction:** For each realized seed $(k, M, a, b)$ and even $t = 2\lceil Q/(2b) \rceil$, set $r = (bt - Q)/2 \in [0, b-1]$ and $G = QI_{Mt} - (S + I_M)\otimes J_t + 2I_M\otimes A$. Block constants give $t((b-1)I_M - S) \succeq 0$ with $k$-dimensional kernel; block sum-zero vectors give $QI_{Mt} + 2I_M\otimes A \succeq (Q - 2r)I \succ 0$ whenever $Q > 2r$.
2. **Sharp Alternating Eigenvalue:** For $z = \mathbf{1}_M \otimes (1, -1, 1, -1, \dots)$, $Az = \lambda_A(z) z$ where $\lambda_A(z) \in \{-3, -2, -1, 0, +1\}$ (independent of $r$ and $b$), so $\lambda_z = Q + 2\lambda_A(z) \ge Q - 6 > 0$. The Schur-complement extension $\widehat{G}$ adding $u = d - d_-$ lines and dimensions is PSD of exact rank $Mt - k + u$ iff $(q - 1)\lambda_z > (Mt - \lambda_z) u$.
3. **Bukh–Cox Upper Bound (Rational-Safe):** By Bukh–Cox (`arXiv:1803.02949`, Theorem 2(a)), $n = d + k + 1$ unit vectors in $\mathbb{R}^d$ have coherence $\ge (\beta_{k+1} n - 1)^{-1}$. Thus any $d + k + 1$ equiangular lines of cosine $1/q$ satisfy $d + k + 1 \ge Q / \beta_{k+1} = L_k Q$. Defining $d_+ := \lceil L_k Q \rceil - k - 2$ enforces $d + k + 1 < L_k Q$ **strictly** even when $L_k Q \in \mathbb{Z}$ (essential at $5 \mid Q$ for $k = 6$ and $7 \mid Q$ for $k = 22$, where Gerzon equality is attained by the $k = 7$ and $k = 23$ configurations!).
4. **Complete Coverage for All Odd $q \ge q_0(k)$:** Our Lean 4 theorem `asymptotic_interval_universal` (instantiated for all 7 seeds `seed_k2_asymptotic` through `seed_k23_asymptotic`) proves all four conditions hold unconditionally for all even $Q \ge Q_{\mathrm{asymp}}(k)$, and exact zero-float certificate `CERT-2` verifies every odd $q \in [q_0(k), Q_{\mathrm{asymp}}(k) + 19]$ directly.

---

## 3. Bridge to `lluiseriksson/frame-erasure-grassmannian-geometry`

Every seed ETF $(k, M, a)$ in Theorem 1 minimizes the Welch frame potential $\Phi(F) = \frac{M^2}{k}$ and achieves the Grassmannian erasure minimax floor formalized in [`lluiseriksson/frame-erasure-grassmannian-geometry`](https://github.com/lluiseriksson/frame-erasure-grassmannian-geometry) (`ARR-2026-42N6AAZPF18FF9EB`). The Seidel-block extension $G = QI_{Mt} - (S + I_M)\otimes J_t + 2I_M\otimes A$ transfers those 7 optimal real ETFs into infinite families of extremal low-coherence spherical codes at arbitrary odd reciprocal cosines $1/q$.

---

## 4. Verification & Epistemic Ledger

- **Lean 4.36.0 Formalization:** [`lean/EquiangularFixedAngle.lean`](lean/EquiangularFixedAngle.lean) — zero external imports, compiled with `-DwarningAsError=true` (**EXIT 0, 14/14 theorems, `0 errors`, `0 warnings`, `0 sorry`, `0 Classical.choice`**, axioms strictly `[propext, Quot.sound]`).
- **Exact Zero-Float Python Verifier:** [`src/verify_equiangular_fixed_angle.py`](src/verify_equiangular_fixed_angle.py) & [`certs/equiangular_fixed_angle_certs.json`](certs/equiangular_fixed_angle_certs.json) — **3/3 SHA-256 certificates `ALL PASS`** (`CERT-1` exact $\mathbb{Z}$ Seidel minimal polynomials + exact $\mathbb{Q}$-$LDL^\top$ PSD/rank on extended Gram matrices for $k \in \{2,3,5,6,7\}$; `CERT-2` exact sharp $q_0(k)$ across all 7 seeds; `CERT-3` exhaustive classification over $a \in [2, 60]$).
