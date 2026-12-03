# Cycle #182 — Sharp Exponential Recovery Tightening ($9^h \to 3^h$, $4^r \to 3^{r-1}$), Universal $K$-Scale & Piecewise-Convex Optimality, and Complete Three-Part Exact-$\mathbb{Q}$ / Lean 4 Audit of `arXiv:2612.02554`

- **Source paper:** Xiyu Hu, *"Power Improvements: Maxima of Sine Sums, the Circle and Divisor Problems, and Point-to-Point Geodesic Counting on Translation Surfaces"*, [arXiv:2612.02554](https://arxiv.org/abs/2612.02554) (`math.NT`).
- **Artifacts in this bundle:**
  - Exact zero-float pure-stdlib verifier: [`src/verify_power_improvements_sharp.py`](src/verify_power_improvements_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, `0.08s`).
  - Deterministic SHA-256 certificate: [`certificates/power_improvements_sharp_cert.json`](certificates/power_improvements_sharp_cert.json) (`469baae13bdc55e5202a39ba9aea25d034ca04c8c4d8df6bd8db83bd0cdc93b9`).
  - Zero-dependency Lean 4.36.0 formalization (20 theorems, `5.32s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**): [`lean/PowerImprovementsSharp.lean`](lean/PowerImprovementsSharp.lean).

---

## 1. Sharp Mathematical Advances Across All Three Parts

### Part I (`sine.tex` — Bourgain–Konyagin Sine-Sum Problem: $\msin(N) \gg N^{4/7} / (\log 2N)^{9/7}$)
1. **Strict Exponential Base Tightening $9^h \to 3^h$ in Finite Taylor Recovery (Prop. 6.1):**
   In `sine.tex` (eq. (6.4)), Hu bounds the negative-exponent Taylor coefficient $\binom{\kappa_y - m + j - 1}{j}$ by $\binom{2h}{j}$, yielding $|\mathcal L_y(z^m)| \le \sum_{j=0}^d 2^j \binom{2h}{j} \le 9^h$. Because $0 \le m \le \kappa_y \le s$ and $0 \le j \le d = h - s$ jointly enforce $\kappa_y - m + j - 1 \le s + d - 1 = h - 1 < h$ (and $m - \kappa_y \le h$ in the positive-exponent case), we prove **universally** (`sine_recovery_sharp_3_pow_h_universal`) that:
   $$\left|[v^j](-1+v)^{m-\kappa_y}\right| \le \binom{h}{j} \quad\Longrightarrow\quad |\mathcal L_y(z^m)| \le \sum_{j=0}^{h-s} 2^j \binom{h}{j} \le \mathbf{3^h},$$
   cutting the exceptional-path multiplier from $(1 + 9^h)$ to $(1 + 3^h)$ (a $3^h$-factor exponential tightening).
2. **Strict Coefficient-Cost Tightening $4^r \to 3^{r-1}$ (eq. (6.6)):**
   Similarly, replacing the loose $\binom{\kappa_y+i-1}{i} \le 2^{r-1}$ + geometric sum ($4^r$) by $\binom{\kappa_y+i-1}{i} \le \binom{r-1}{i}$ gives the exact universal bound (`sine_coeff_cost_sharp_3_pow_r_minus_1_universal`):
   $$\sum_{i=0}^{r-s} 2^i \binom{\kappa_y + i - 1}{i} \le \sum_{i=0}^{r-1} 2^i \binom{r-1}{i} = \mathbf{3^{r-1}} < 4^r.$$
3. **Exact 5-Variable LP Duality Certificate for `N^{4/7} (log N)^{-9/7}`:**
   Formally certifies both the power optimum ($\delta \le 1/14$, $\alpha = 1/7$) and the 5-variable logarithmic LP optimum ($a \le -9/7$, $b = 3/7$, $\gamma = \lambda = \sigma = 1$) via the exact dual multipliers `(4, 1, 1, 2, 9)`.

### Part II (`circle.tex` — Gauss Circle & Dirichlet Divisor Problems: $34/109$ and $295/949$)
1. **Universal $K$-Scale Multiscale Recursion Optimality ($e_1^{(K)} \le 9/16$, Sec. 8 Step 6):**
   For arbitrary $K \ge 1$ nested grids $0 = a_0 \le a_1 \le \dots \le a_K = 1/3$ satisfying the freezing/cubic-cone constraint $a_j \le \min(1/3, (1 + 4 a_{j-1})/6)$, we derive and prove universally (`circle_k_scale_recurrence_closed_form_universal`) the exact closed form:
   $$e_1^{(K)}(a_1, \dots, a_K) = \sum_{j=1}^{K-1} \frac{1}{2}\left(\frac{3}{4}\right)^{j-1} a_j + 2\left(\frac{3}{4}\right)^{K-1} a_K.$$
   We prove universally (`circle_k_scale_optimality_le_9_16_universal`) that $K = 1, 2$ cannot reach $1/3$ ($a_1 \le 1/6$, $a_2 \le 5/18$), while for **every** $K \ge 3$ and every admissible scale sequence, **$e_1^{(K)} \le 9/16$**, uniquely maximized by Hu's 3-scale greedy schedule $(1/6, 5/18, 1/3)$ (any $K \ge 4$ refinement with $a_3 < 1/3$ strictly loses).
2. **Exact Piecewise-Linear Convex Optimality of $N \asymp M\rho^{-2/5}$ (`d = a`, Sec. 9):**
   At $p = 640/949$ ($D = 0$), we prove (`circle_piecewise_convex_d_eq_a_optimality_universal`) that the eighth-moment exponent $E(a + \delta)$ is strictly piecewise-linear convex in $\delta = d - a$, with exact left slope **$-\frac{9}{64} < 0$** (Watt regime $\delta \le 0$) and exact right slope **$+\frac{15}{64} > 0$** (deep `B_Q` regime $\delta \ge 0$, where $P/(n_0 t^2) = W^2 T^{5\delta}$), proving $d = a$ is the unique sharp minimum yielding $295/949$.
3. **Complete Zero-Float Exact-$\mathbb{Q}$ & Lean-Kernel Audit of Every Rational Bound in Sections 7, 8, 9 & 11:**
   - Theorem II.1 (`34/109`): all 11 trapezoid minima (`101/1090 .. 35/109`), intersections `p_0 = 137/218`, `p_1 = 70/109`, and all 4 Watt endpoints (`12/109, 135/763, -1/109, -15/1744`).
   - Theorem II.2 (`295/949`): all 9 `[p_a, p_l]` bounds (`-1/1500, -1/58`), Sargos B-process pair `(969/4058, 4829/8116)` and bound `6068/19553 < 295/949`, all 12 Watt bounds (`193/1898, 69375/385294, -1/146, -3/464`), all 4 standard-length endpoints (`65257/210000, 130513/420000, 4341/14000, 13/42 < 777/2500 < 295/949`), geometric margin `9/928 > 1/200`, ratio window `y/w ∈ [3796/1125, 4]`, `37/120 < 295/949`, and `59p/128 = (10-p)/30 -> (640/949, 295/949)`.
   - Corollary 11.2 (`q^2 - 3q - 8 <= 0`, `q = 9/2 -> [11/7, 3]`, `q = 47/10 -> [61/33, 13/7]`), triple-zero cell-independence identity (Sec. 8 Step 3), and Lemma 6.1 $\mathrm{SL}_2(\mathbb{Z})$ determinant-one identity. **0 discrepancies.**

### Part III (`flat.tex` — Point-to-Point Geodesic Counting on Translation Surfaces)
- Proves universally (`flat_transfer_lp_upper_bound_universal`, `flat_transfer_schedule_strict_feasibility_universal`) that the 6-constraint variance error budget has exact LP optimum $\sup \eta = \min(b, 2\kappa/3, 1)$ (with the occupation-error constraint giving $4\kappa/5 > 2\kappa/3$), certifies strict positive margin across all 6 constraints for Hu's explicit parameter schedule, proves the $k$-copy unfolding Cauchy–Schwarz inequality universally over `List Int` (with 0 `Classical.choice`), and certifies the genus-2 3-square example (`> 40×` cross-product separation between near-parallel and transverse connections).
