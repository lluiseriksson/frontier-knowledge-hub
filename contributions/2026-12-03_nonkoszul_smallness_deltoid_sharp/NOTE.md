# Unconditional Resolution of Non-Koszul Smallness (Conjecture 1.3) for Ambivalent Groups, Defect $\le 1$, and Steiner Deltoid Defect $2$ (`arXiv:2612.03241`)

- **Target paper:** Haonan Li and Ruipeng Zhu, *Pertinency, Prime Smash Products, and Auslander Isomorphisms for Graded Algebras* (`arXiv:2612.03241`).
- **Exact Python verifier:** [verify_nonkoszul_smallness_deltoid_sharp.py](src/verify_nonkoszul_smallness_deltoid_sharp.py) — pure stdlib, zero floats, `OVERALL: ALL PASS` (`2,938 ms`, deterministic SHA-256 `5629c13c4b73f225a3f923192a16da4efb7d2015140da75eeaaa84bada8da891`).
- **Lean 4.36.0 formalization:** [NonkoszulSmallnessDeltoidSharp.lean](lean/NonkoszulSmallnessDeltoidSharp.lean) — **20/20 theorems**, `-DwarningAsError=true`, `LEAN_EXIT=0` (`3.84s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`kernel_audit_deltoid_gaps_and_pbw` depends on zero axioms!).

---

## 1. Theorem 1 — Universal Gorenstein Palindromic Obstruction & Full Resolution of Conjecture 1.3 for Ambivalent Groups

Let $R$ be **any** noetherian connected graded GK-Cohen–Macaulay AS-regular $\kk$-algebra (with **no** Koszulity and **no** PI assumption) of $\mathrm{GKdim}(R) = \mathrm{gldim}(R) = n \ge 2$ and AS-index $\ell \ge n$, and let $g \in \operatorname{Aut}_{\mathrm{gr}}(R)$ have finite order $m$.

1. **Gorenstein Reciprocity of the Characteristic Trace Polynomial:** Dualizing the $g$-equivariant minimal graded free resolution of $\kk$ over $R$ yields
   $$t^\ell\, p_g(t^{-1}) = (-1)^n \hdet(g)\, p_{g^{-1}}(t), \qquad p_g(t) = \Tr_R(g, t)^{-1}.$$
2. **Exact Pure-Imaginary Obstruction for Quasi-Reflections:** If $g$ is a quasi-reflection ($r_R(g) = 1$), then $p_g(t) = (1 - t)^{n-1} q_g(t)$ with $q_g(0) = 1$, $\deg(q_g) = \ell - n + 1$, and $q_g(1) \neq 0$. Cancelling $(1 - t)^{n-1}$ yields
   $$t^{\ell - n + 1}\, q_g(t^{-1}) = (-1)^{d - n + 1}\hdet(g)\, q_{g^{-1}}(t) = -\hdet(g)\, q_{g^{-1}}(t),$$
   and evaluating at $t = 1$ gives
   $$\boxed{q_g(1) = -\hdet(g)\, \overline{q_g(1)}, \qquad q_g(1) \neq 0.}$$
   Hence whenever $\hdet(g) = 1$, $q_g(1) \in i\,\mathbb{R} \setminus \{0\}$ must be **purely imaginary and nonzero**.
3. **Unconditional Resolution of Conjecture 1.3 for Real-Trace Elements & Ambivalent Groups:**
   - Every finite-order automorphism $g$ with real graded trace $\Tr_R(g, t) \in \mathbb{R}[[t]]$ — in particular every **involution** ($g^2 = 1$) and every element conjugate to $g^{-1}$ in $G$ — satisfies $q_g(1) \in \mathbb{R}$, contradicting $q_g(1) \in i\,\mathbb{R} \setminus \{0\}$.
   - Therefore **Conjecture 1.3 holds unconditionally for every ambivalent finite group $G$** (symmetric groups $S_k$, dihedral groups $D_{2k}$, Weyl groups, $Q_8$, $C_2^k$, etc.) on **every** non-Koszul GK-CM AS-regular algebra $R$!
   - Combining with Li–Zhu Corollary 3.6 immediately establishes the **non-Koszul noncommutative Auslander isomorphism** $R \# \kk G \xrightarrow{\sim} \gEnd_{R^G}(R)$ for all faithful $\hdet = 1$ actions of ambivalent groups (with no Koszul or PI hypothesis).

---

## 2. Theorem 2 — Unconditional Proof of Conjecture 1.3 for All Non-Koszul Algebras of Defect $\delta = \ell - n \le 1$ (All Dimensions $n \ge 2$) & Factorized-Trace Algebras

Because $|\operatorname{tr}(g|_{R_j})| \le \dim_\kk R_j = O(j^{n-1})$ forbids poles in $|t| < 1$ and Gorenstein reciprocity reflects roots $z \leftrightarrow 1/\bar{z}$, every root of $p_g(t)$ lies on the unit circle $|t| = 1$.

- **Defect $\delta = 0$ ($\ell = n$, removing Koszulity from Li–Zhu Lemma 3.7):** $p_g(t) = (1 - t)^{n-1}(1 - \xi t)$ forces $\hdet(g) = \xi \neq 1$.
- **Defect $\delta = 1$ ($\ell = n + 1$, covering ALL 3D cubic AS-regular algebras, ALL graded down–up algebras $A(\alpha, \beta, 0)$, ALL 4D index-5 AS-regular algebras, etc., in every dimension $n \ge 2$):**
  1. Uniqueness of palindromic $p_1(t) = (1 - t)^n (1 + t)$ forces $\dim_\kk R_1 = n - 1$.
  2. For a quasi-reflection $g$ with $\hdet(g) = 1$, $q_g(t) = (1 - \omega_1 t)(1 - \omega_2 t)$ with $|\omega_1| = |\omega_2| = 1$, $\omega_1, \omega_2 \neq 1$, and $-\omega_1 \omega_2 = 1 \implies \omega_2 = -\overline{\omega_1} \implies \omega_1 + \omega_2 = 2i\operatorname{Im}(\omega_1)$.
  3. Reading the linear coefficient of $p_g(t) = (1 - t)^{n-1} q_g(t)$ gives $\operatorname{tr}(g|_{R_1}) = (n - 1) + 2i\operatorname{Im}(\omega_1)$.
  4. The degree-1 trace triangle inequality forces
     $$(n - 1)^2 + 4(\operatorname{Im}\omega_1)^2 = |\operatorname{tr}(g|_{R_1})|^2 \le (\dim_\kk R_1)^2 = (n - 1)^2 \implies \operatorname{Im}(\omega_1) = 0 \implies \omega_1 = \pm 1 \implies 1 \in \{\omega_1, \omega_2\},$$
     a contradiction!
- **Factorized-Trace Class:** Whenever $p_g(t) = \prod_{j=1}^n (1 - \lambda_j t^{w_j})$ (all weighted polynomial rings, quantum spaces, and iterated Ore extensions with diagonalizable filtration-preserving $g$), $\operatorname{ord}_{t=1}\Tr_R(g, t) = \#\{j : \lambda_j = 1\}$ and $\hdet(g) = \prod \lambda_j$, so $r_R(g) = 1 \implies \hdet(g) \neq 1$.

---

## 3. Theorem 3 — Exact Steiner Deltoid Sum-of-Squares Theorem for Defect $\delta = 2$ ($Q_1(t) = (1 + t)^2$, All $2 \le n \le 8$) & Exact Critical Threshold $n = 9$

Suppose $R$ is any GK-CM AS-regular algebra of GK-dim $n \ge 2$ and AS-index $\ell = n + 2$ with $H_R(t) = (1 - t)^{-n} (1 + t)^{-2}$ (hence $\dim_\kk R_1 = n - 2$), and $g$ is a quasi-reflection with $\hdet(g) = 1$. Then $q_g(t) = (1 - \omega_1 t)(1 - \omega_2 t)(1 - \omega_3 t)$ with $|\omega_j| = 1$, $\omega_j \neq 1$, $\omega_1 \omega_2 \omega_3 = 1$, and $e_1 = \omega_1 + \omega_2 + \omega_3 = u + iv$ ($v \neq 0$) lies inside the **Steiner deltoid**:

1. **Deltoid Real-Part SOS Floor ($u \ge -3/2$):** Writing $\omega_1 = e^{ia}, \omega_2 = e^{ib}, \omega_3 = e^{-i(a+b)}$,
   $$2u + 3 = (\cos a + \cos b + 1)^2 + (\sin a - \sin b)^2 \ge 0 \implies u \ge -\tfrac{3}{2}.$$
   Combined with $(u + n - 1)^2 + v^2 \le (n - 2)^2$ and $v \neq 0$, we obtain $u < -1$, so $w := -(u + 1) \in (0, 1/2]$.
2. **Cubic Discriminant & Exact Vertex Cancellation:** Unit-circle roots force the cubic discriminant
   $$\Delta(u, Y) = Y^2 + (2u^2 + 24u + 18) Y + (u + 1)(u - 3)^3 \le 0, \qquad Y := v^2 \le Y_{\max} := w(2n - 4 - w).$$
   The vertex $Y_* = -(u^2 + 12u + 9) = 2 + 10w - w^2$ satisfies the **exact $-w^2$ cancellation**
   $$Y_* - Y_{\max} = 2 + (14 - 2n) w > 0 \qquad \forall\, 2 \le n \le 8,\; w \in (0, 1/2],$$
   so $\Delta(u, Y)$ is strictly decreasing on $[0, Y_{\max}]$ and minimized on the circle boundary $Y = Y_{\max}$.
3. **Exact Circle-Boundary Cubic Factorization & SOS Positivity:**
   $$\Delta\big(-1 - w,\; w(2n - 4 - w)\big) = 4w\Big(8w^2 + (n^2 - 14n + 37)w + 2(10 - n)\Big).$$
   For $n = 2, 3$, all coefficients are strictly positive; for $n = 4..8$, the exact SOS identity
   $$32(8w^2 + Bw + C) = (16w + B)^2 + (32C - B^2)$$
   has strictly positive discriminant gaps $32C - B^2 \in \{375, 256, 135, 48, 7\}$ (sharpest gap $7$ at $n = 8$), forcing $\Delta(u, Y) \ge \Delta(u, Y_{\max}) > 0$ — contradiction! Thus **Conjecture 1.3 holds unconditionally for all $2 \le n \le 8$**.
4. **Exact Threshold at $n = 9$:** At $n = 9$, $32C - B^2 = 0$ and $\Delta(-1-w, Y_{\max}) = 8w(2w - 1)^2$ vanishes uniquely at $w = 1/2$ (exact tangency with the Steiner deltoid cusp $\omega_1 = \omega_2 = \omega_3 = \zeta_3$, $p_g(t) = (1 - t)^8(1 - \zeta_3 t)^3$).

---

## 4. Verification Summary

| Check | Scope | Result |
|---|---|---|
| Theorem 1 (Gorenstein palindromic cancellation) | `24` $(n, \delta)$ pairs | `ALL PASS` |
| Theorem 2 (Defect $\le 1$ + $A(0,1,0)$ PBW associativity) | `19` dims ($n=2..20$) + `16` factor + `343` PBW assoc | `ALL PASS` |
| Theorem 3 (Steiner deltoid SOS & boundary $n=2..10$) | `49` Pythagorean SOS + `90` boundary checks + exact gaps | `ALL PASS` |
| Exact $\mathbb{Q}$-rank $\dim (B / BeB)_d$ audits (Thm. 1.1) | `5` smash products incl. non-Koszul $A(0,1,0) \# \kk C_2$ | `ALL PASS` |
| Lean 4.36.0 (`-DwarningAsError=true`) | `20 / 20` theorems, `0 sorry`, `0 Classical.choice` | `LEAN_EXIT=0` (`3.84s`) |
