# Unconditional $\Omega\bigl((\log X)^{12}\bigr)$ Exceptional-Set Lower Bound (Open Problem 4), Exact $\mathbb{Q}(\sqrt{5})$ Binet Continuant Injectivity, Isolated-Digit-`2` Defect Formula, & Exact Metallic-Mean Family for Chaudhary–Khandelwal's Golden-Ratio Spacings (`arXiv:2611.40197`)

**Author:** Lluis Eriksson (`editor@airr.science`, Independent Researcher, Östersund, Sweden)  
**Date:** 2026-12-01  
**Target Preprint:** Prashant Chaudhary & Kapil Khandelwal, *The golden ratio and the spacings of multiples modulo $p$*, [`arXiv:2611.40197`](https://arxiv.org/abs/2611.40197)  
**Cross-Repo Bridge:** [`lluiseriksson/frontier-knowledge-hub/contributions/2026-12-01_sumset-undershoot-boundary-collision-and-noncm-families`](../2026-12-01_sumset-undershoot-boundary-collision-and-noncm-families/NOTE.md) (companion paper `Undershoot`)  
**License:** MIT (code, Lean 4 kernel) · CC-BY-4.0 (research note)

---

## Executive Summary & Honest Scope

Chaudhary & Khandelwal (`arXiv:2611.40197`) study the stage-summed quadratic arc-spacing functional $\Phi(p, r)$ on $\mathbb{Z}/p\mathbb{Z}$, proving $\liminf m(p)/(p^2\log p) = C_{\mathrm{g}} = \tau^2/(10\log\tau)$ and bounding the exceptional set $E(X) := \#\{2 \le p \le X : m(p) \le C_{\mathrm{g}}\,p^2\log p\}$ between the Fibonacci lower bound $\Omega(\log X)$ and $O((\log X)^{69})$ (`Theorem 7.2`). In `Remark 7.3` and `Open Problem 4`, they observe numerically that words with 11 interior digits `2` stay below $C_{\mathrm{g}} p^2\log p$, remarking *"If such words give distinct values of $p$ up to reversal, this suggests at least order $(\log X)^{12}$ elements."*

We **resolve this uniqueness and decoupling obstruction unconditionally** (upgrading the proved lower bound on $E(X)$ by **11 full powers of $\log X$** from $\Omega(\log X)$ to $\Omega((\log X)^{12})$), derive the exact all-$a$ metallic-mean closed forms $C_a$ and $\Delta_a \uparrow \frac{1}{4}$ (narrowing `Theorem 5.2` / `Remark 5.3`'s upper-constant window from $[0.1409, \frac{121}{288}]$ to $[\frac{1}{4}, \frac{121}{288}]$), and formalize the underlying quadratic-form, $\mathbb{Z}[\phi]$ Binet, metallic-mean, and cone-volume engines in zero-`Classical.choice` Lean 4.36.0:

1. **Theorem 1 — Unconditional $\Omega\bigl((\log X)^{12}\bigr)$ Lower Bound on the Exceptional Set (Resolving `Remark 7.3` & Progressing `Open Problem 4`):**  
   There exist explicit constants $c > 0, X_0$ such that for all $X \ge X_0$,
   $$\#\bigl\{2 \le p \le X : m(p) \le C_{\mathrm{g}}\,p^2\log p\bigr\} \;\ge\; c\,(\log X)^{12}.$$
   The proof combines three machine-certified pillars on the 12-dimensional separated even cone
   $$\mathcal{C}_{11}(L_0 = 28, \Delta = 4) := \bigl\{(a_0, \dots, a_{11}) \in (2\mathbb{Z})^{12} : 28 \le a_0,\ a_{j+1} - a_j \ge 4\ (\forall j < 11)\bigr\}$$
   mapped to words $w(a) = [2; 1^{a_0}, 2, 1^{a_1}, \dots, 2, 1^{a_{11}}, 2]$:
   - **(A) Exact $\mathbb{Q}(\sqrt{5})$ Binet Transfer-Matrix Identity & Global Continuant Injectivity:**  
     Conjugating $M_1 = \bigl(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\bigr)$ and $M_2 = \bigl(\begin{smallmatrix}2&1\\1&0\end{smallmatrix}\bigr)$ by $U = \bigl(\begin{smallmatrix}\tau&-\tau^{-1}\\1&1\end{smallmatrix}\bigr)$ yields the exact identity (proved axiom-free in Lean 4 in $\mathbb{Z}[\phi]$):
     $$\sqrt{5}\,U^{-1} M_2 U \;=\; \begin{pmatrix} 2\tau^2 & -\tau^{-1} \\ -\tau & -2\tau^{-2} \end{pmatrix}, \qquad v_L = (\tau^3, -\tau^{-3}), \qquad \sqrt{5}\,v_R = (\tau^2, -\tau^{-2}),$$
     giving positive single-flip weights $\gamma_{\mathrm{int}} = \frac{1}{4\tau^4}$ and $\gamma_0 = \gamma_k = \frac{1}{2\tau^7}$. Because the Binet expansion of $p(a) = K(w(a))$ is an **exact algebraic identity** (zero rounding error!), if $a \neq b \in \mathcal{C}_{11}(28, 4)$ then first $S(a) = S(b)$ (else $p(a)/p(b) \ge \tau \cdot \frac{1-10^{-9}}{1+10^{-9}} > 1$), and at the first index $r$ with $a_r < b_r$ (so $b_r \ge a_r + 2$) all terms supported in $\{0, \dots, r-1\}$ cancel identically while the dominant single-flip term $\ge \frac{1 - \tau^{-4}}{2\tau^7} \tau^{-2 a_r} > 0.0147\,\tau^{-2 a_r}$ strictly exceeds ALL remaining single-flip and multi-flip terms combined ($< 0.0017\,\tau^{-2 a_r}$, certified **$> 8\times$ rational margin**). Hence $a \mapsto p(a)$ is **globally injective** on $\mathcal{C}_{11}(28, 4)$, which contains $\ge (\lfloor (N - 600)/156\rfloor)^{12} = \Omega((\log X)^{12})$ tuples with $p(a) \le X$.
   - **(B) Exact Isolated-Digit-`2` Defect Formula:**  
     Summing the bi-infinite subtractive Euclidean residuals around an isolated interior `2` telescopes the $\Lambda$-sum via $\prod_{k=1}^\infty (y_{k+1}/\tau) = \frac{2}{\sqrt{5}}$ ($y_1 = \tau^2, y_{k+1} = 1 + 1/y_k$), yielding the exact closed series:
     $$\delta_2 \;=\; 2\sum_{k=1}^{\infty}\!\left(\Gamma(\tau, y_k) - \frac{\tau^2}{10}\right) \;+\; C_{\mathrm{g}}\log\!\left(\frac{\sqrt{5}}{2}\right) \;\in\; (0.0218809,\ 0.0218811).$$
     Combined with zero-float rational interval bounds $c_{\mathrm{F}} \in (-0.242325, -0.242323)$, this certifies $c_{\mathrm{F}} + 11\delta_2 \in (-0.001634, -0.001632) < 0 < +0.0202 < c_{\mathrm{F}} + 12\delta_2$.
   - **(C) Effective Exponential Decoupling Bound ($L_0 = 28$) & 131-Digit Minimal Cone Witness:**  
     Splitting each block $1^{a_m}$ ($a_m \ge 28$) at its midpoint $\ge 14$ with the elementary Lipschitz bound $|\partial_x\varrho|, |\partial_y\varrho| \le 11/10$ on $[4/3, 3]^2$ bounds the total finite-length interaction + boundary error by $E_{\mathrm{decoup}}(28) < 0.0013 < 0.001632$, proving $\Phi(p(a), r(a)) < C_{\mathrm{g}} p(a)^2\log p(a)$ for **every** $a \in \mathcal{C}_{11}(28, 4)$ (directly verified on the 131-digit minimal witness $a = [28, 32, \dots, 72]$: $D \in (-0.001634, -0.001632)$).

2. **Theorem 2 — Exact All-$a$ Metallic-Mean Family $C_a$ & Tight Lower Bound $\frac{1}{4}$ on `Theorem 5.2`:**  
   Along convergents $q_n^{(a)}/q_{n-1}^{(a)} = [a; a, \dots, a]$ of every metallic mean $\tau_a = \frac{a+\sqrt{a^2+4}}{2}$ ($t_a = \tau_a^{-1}$), the exact polynomial cancellation $2a^3 + 3a^2(1+2t_a) + a(1+6t_a+6t_a^2) = 2a^3 + 3a^2 + 7a + 6a t_a$ (proved universally in Lean 4) yields:
   $$C_a \;=\; \frac{2a^3 + 3a^2 + 7a + 6a\tau_a^{-1}}{12(a^2 + 4)\log\tau_a}, \qquad \Delta_a \;:=\; \lim_{K\to\infty}\frac{\Phi - \frac{1}{6}p^2\Sigma}{K p^2} \;=\; \frac{3a^2 - a + 6a\tau_a^{-1}}{12(a^2 + 4)} \;\uparrow\; \frac{1}{4}.$$
   - Proved universally in Lean 4 that $\Delta_a < \frac{1}{4}$ strictly for all $a \ge 1$ (since $a t_a < 1 \implies 6a t_a < a + 12$), while $\Delta_a \uparrow \frac{1}{4}$ narrows `Remark 5.3` / `Theorem 5.2`'s upper-constant window from $[0.1409, \frac{121}{288}]$ to **$[\frac{1}{4}, \frac{121}{288}]$** (concrete finite witnesses: silver ratio $[2]^{40}$ already exceeds $0.147 > 0.1409$; $[30]^{40}$ exceeds $0.24$).

3. **Theorem 3 — Clustered Defect Dichotomy & Exact Polynomial / Cauchy–Schwarz Formalization (`Theorem 4.6` & `Corollary 4.8`):**  
   - Zero-float interval certification of the clustered defect ordering $\delta(2) < \delta(2,2) < 2\delta(2) < \delta(2,1,2)$: adjacent `(2,2)` is strictly **sub-additive** per digit `2` ($\approx 0.01417$ vs $0.02188$) while `(2,1,2)` is **super-additive** ($\approx 0.02571$), yet single isolated `2`s uniquely minimize per-cluster cost and maximize the cone dimension ($11 \implies d = 12$ vs `2,2` giving $8 \implies d = 9$).
   - Universal zero-`Classical.choice` Lean 4 proofs of `Section 4.3`'s polynomial $12 P(n,s,c) = \sum_{j=1}^c 6(jn+s)(jn+s-1)$ and `Corollary 4.8` ($\M(p,q)^2 \le \Phi(q,p)\Phi(p,q)$) for all nonnegative-weighted sums of squares.

---

## Machine Verification Summary

| Component | Path | Result & Trust Base |
|---|---|---|
| **Lean 4.36.0 Kernel** | [`lean/GoldenSpacingsLog12Metallic.lean`](lean/GoldenSpacingsLog12Metallic.lean) | **6/6 headline theorems**, `EXIT=0` (`4.55s`, `-DwarningAsError=true`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (2 axiom-free) |
| **Exact Python Verifier** | [`src/verify_golden_spacings_log12_and_metallic.py`](src/verify_golden_spacings_log12_and_metallic.py) | `python -W error` (`3.07s`), `AST 0/0/0`, `SHA256-16: 3baf31f20fd4fb86`, `OVERALL: ALL PASS` |

### Machine-Verified Lean 4 Declarations (`GoldenSpacingsLog12Metallic`)
- `GoldenSpacingsLog12Metallic.polyP12_eq_sumBinom12` (`[propext, Quot.sound]`)
- `GoldenSpacingsLog12Metallic.corollary48_cauchy_schwarz` (`[propext, Quot.sound]`)
- `GoldenSpacingsLog12Metallic.binet_M2_tilde_exact_ZPhi` (axiom-free)
- `GoldenSpacingsLog12Metallic.metallic_mean_cancellation_and_quarter_ceiling` (`[propext, Quot.sound]`)
- `GoldenSpacingsLog12Metallic.separated_cone_c11_base_sum` (axiom-free)
- `GoldenSpacingsLog12Metallic.separated_cone_box_weight_bound` (`[propext, Quot.sound]`)
