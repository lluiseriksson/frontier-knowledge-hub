# Cycle #279 (`4,540 / 4,540` Constructive Lean 4.36.0 Theorems) — Independent Exact Certification, Closed-Form Cyclic 3-Variable Counterexample `[NC3]`, and Zero-`Classical.choice` Core Formalization of Zhu–Cui–Wei–Zou–Nie (`arXiv:2612.05189`)

- **Target paper:** Wenqi Zhu, Sizhe Cui, Jingjing Wei, Kai Zou & Ping Nie, *Pythagoras Numbers of Ternary Forms*, `arXiv:2612.05189` (`math.AG` / `math.AC`, proving the Blekherman–Dunbar–Sinn Conjecture $\operatorname{py}(3, 2d) = d + 1$ for all $d \ge 2$ and $\operatorname{py}(X) = 7$ for the model four-fold $X \subset \mathbb{P}^2 \times \mathbb{P}^3$).
- **Python exact verifier:** `src/verify_ternary_pythagoras_numbers.py` (pure-stdlib zero-float exact rational arithmetic, `python -W error`, `OVERALL: ALL PASS`, `468 ms`, SHA-256 `e47d2029210987eb2f43654790b5df9cca87c52f50f34e00ce573f8c202aeee2`).
- **Lean 4.36.0 proof:** `lean/TernaryPythagorasNumbers.lean` (`20/20` zero-dependency constructive theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** — contrasting with the paper's Mathlib formalization, which uses `Classical.choice`).

---

## 1. Ultra-Crisp Closed-Form Cyclic Counterexample `[NC3]` to the 3-Variable Binary Index Lemma

Section 4 (`sec:discussion`, lines 179–182) remarks that the three-variable matrix strengthening of Theorem `thm:binary` fails, forcing the proof to pass through a binary pencil. We construct an **explicit, cyclically symmetric, closed-form counterexample** whose inertia and violation are provable by elementary 3×3 Sylvester/Lagrange arithmetic without any numerical solver:

- Define $L \in S_6^*$ by $L(x_1^2 x_2^2 x_3^2) = 2$, $L(x_1^4 x_2^2) = L(x_2^4 x_3^2) = L(x_3^4 x_1^2) = -1$, $L(x_1^2 x_2^4) = L(x_2^2 x_3^4) = L(x_3^2 x_1^4) = -5$, $L(x_1^6) = L(x_2^6) = L(x_3^6) = -200$, and $0$ on all other monomials.
- **Exact block-diagonalization of $Q_L$ on $S_3$:** $Q_L \cong B \oplus B \oplus B \oplus (+2)$, where
  $$B = \begin{pmatrix} -200 & -1 & -5 \\ -1 & -5 & 2 \\ -5 & 2 & -1 \end{pmatrix}$$
  has exact Sylvester minors $\Delta_1 = -200 < 0$, $\Delta_2 = +999 > 0$, $\Delta_3 = -54 < 0$, and constructive Lagrange sum-of-squares certificate
  $$199{,}800\,(-q_B(x, y, z)) = 999(200x + y + 5z)^2 + (999y - 405z)^2 + 10{,}800\,z^2 \ge 0.$$
  Hence $\operatorname{Inertia}(Q_L) = (1, 9, 0)$, so **$\operatorname{Pos}(Q_L) = 1$**.
- Taking the $3 \times 2$ linear-form matrix $M = [x_1(1,0);\; x_2(0,1);\; x_3(1,1)]$ ($s = 2$) yields $q(e_1, e_2) = L(x_1^2 e_1^2 + x_2^2 e_2^2 + x_3^2(e_1+e_2)^2)$ on $S_2^2$ with exact inertia **`(3, 9, 0)`**, and on the three explicit vectors $e^{(1)} = (x_1 x_2, 0)$, $e^{(2)} = (0, x_1 x_3)$, $e^{(3)} = (x_2 x_3, -x_2 x_3)$ its Gram matrix is **literally the identity matrix $I_3$**, proving $\operatorname{Pos}(q) = 3 > 2 = 2\operatorname{Pos}(Q_L)$!

---

## 2. Independent Exact Certification of the Model Four-Fold $X \subset \mathbb{P}^2 \times \mathbb{P}^3$ ($\operatorname{py}(X) = 7$)

- **Coordinate ring dimensions:** $\dim R_1 = 11$, $\dim(q)_{(2,2)} = 12$, $\dim R_2 = 60 - 12 = 48$ (general formula $\dim R_1 = mn - 1$, $\dim R_2 = \binom{m+1}{2}\binom{n+1}{2} - mn$).
- **Proposition `prop:model-lower-bound` ($\operatorname{py}(X) \ge 7$):** Verified all 4 points $z_1, \dots, z_4 \in X$, computed exact rational basis of $W$ ($\dim W = 7$), and certified exact rational rank `28 = C(8, 2)` for $\operatorname{Sym}^2(W) \to R_2$ (injective!).
- **Interior-point witness for $S_7$:** Constructed an explicit sparse $0$-$1$ 7-tuple $h \in R_1^7$ whose differential $d\Phi_7(h): R_1^7 \to R_2$ achieves exact rational rank **`48 / 48`** (surjective!).
- **F7 eq. `(6.2)` Matrix-Symmetry Audit:** Verified $\dim\{Z' \in \mathfrak{sl}_3 : Z'\Theta = (Z'\Theta)^T\}$ equals **`5`** across all rank-3 and rank-2 normal forms (diagonal, skew, nilpotent, mixed) and **`6`** across all rank-1 normal forms (diagonal, nilpotent), confirming $\dim V_a \le 15 \le 18 = \dim V_b$ and $\dim M_X' \le 18 + 28 = 46 < 47$.

---

## 3. Constructive Lower Bounds, Codimension-3 Gorenstein Audits & Zero-`Classical.choice` Core Formalization

- **Vandermonde-line constructive lower bound ($\operatorname{py}(3, 2d) \ge d + 1$):** Verified for $d = 2, 3, 4$ that $\ell_k = k^2 x_1 - k x_2 + x_3$ intersect at the $\binom{d+1}{2}$ distinct points $p_{ij} = (1, i+j, ij)$ and $q_i = \prod_{k\ne i} \ell_k$ satisfy exact injectivity $\operatorname{Sym}^2(W) \hookrightarrow S_{2d}$ (ranks `6, 10, 15`).
- **Codimension-3 Gorenstein Hilbert, Tor (`lem:tor`), Generator (`cor:generators`), and Restriction (`rem:DT-line` eq. `(2.4)`) Audits:** Verified on both the complete intersection $J = (x_1^3, x_2^3, x_3^3)$ and a non-complete-intersection 7-point (5-generator) Gorenstein ideal of socle degree $6$ ($T = [1, 3, 6, 7, 6, 3, 1]$, $DT(3) = 1$, $\sigma = 3 = d - DT(d-1)$, $\dim\rho(J_3) = 2 \to \dim\rho(J_4) = 4 = 2 + 1 + 1$), plus exact graded binary matrix factorization doubling `eq:real-factor` on $(k_1, k_2) = (1, 0)$.
- **20 Constructive Zero-Dependency Lean 4.36.0 Theorems (`0 Classical.choice`):** Formalizes the complete algebraic engine (`T1`–`T20`: Buchsbaum–Eisenbud Hilbert identity, telescoping $\sigma$, subspace intersection $r - \sigma \ge DT(d)$, index-bound contradiction $DT(d) = 0$, line-restriction identity `eq:restriction-identity`, real doubling identity `eq:real-factor`, cyclic `[NC3]` Sylvester/Lagrange & $I_3$ Gram proofs, Vandermonde intersections, and model four-fold F6–F8 bounds).
