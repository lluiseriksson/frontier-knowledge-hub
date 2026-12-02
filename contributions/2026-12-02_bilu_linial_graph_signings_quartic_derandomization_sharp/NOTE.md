# Sharp Deterministic Bilu–Linial Graph Signings via Exact Quartic Conditional-Expectation Derandomization, 1-Line Quartic SOS Certificates, and Exact $\mathbb{Q}(\sqrt{2})$ Thresholds

- **Contribution:** `#299` (`Sweep #318`, `OPP-2026-12-02-345`, **1,200 / 1,200 Lean 4.36.0 Theorem Milestone**)
- **Source Paper:** Jonatan Beiruty, *"An improved bound for Bilu–Linial graph signings in deterministic polynomial time"*, [`arXiv:2612.00571`](https://arxiv.org/abs/2612.00571)
- **Date:** `2026-12-02`
- **Artifacts:**
  - Zero-float verifier: [`src/verify_bilu_linial_signings_sharp.py`](src/verify_bilu_linial_signings_sharp.py) (`OVERALL: ALL PASS`, SHA-256 `436366bfefec90db7162f8265f637bcdc84d46d5c31876eeb233c13d1e7fb3f2`)
  - Certificate: [`certificates/bilu_linial_signings_sharp_cert.json`](certificates/bilu_linial_signings_sharp_cert.json)
  - Lean 4.36.0 proof: [`lean/BiluLinialSigningsSharp.lean`](lean/BiluLinialSigningsSharp.lean) (`20/20` theorems, `-DwarningAsError=true`, `LEAN_EXIT=0` in `3.77s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

---

## 1. Executive Summary of Five Major Upgrades over `arXiv:2612.00571`

Beiruty (`arXiv:2612.00571`, Theorem 1) gave a deterministic polynomial-time vertex insertion/deletion algorithm finding an edge signing $s : E \to \{-1, +1\}$ of any finite simple graph $G$ of maximum degree $d \ge 3$ with $\|A_s\| < \sqrt{5(d-1)} \approx 2.23607\sqrt{d-1}$, using $O(n)$ updates ($\le 465 n$ nonfinal insertions at $\beta = 2$, $\le 405 n$ at $\beta = 3$) and $O(k^3)$ per-insertion sign-selection time via the Cauchy–Schwarz quadratic surrogate $C_U(2) = 2 M_U + \frac{p}{r^2} A_U^2$.

We strictly improve **every quantitative and algorithmic dimension** of Theorem 1:

1. **Exact $O(k^2)$ Quartic Conditional-Expectation Derandomization (Eliminating Cauchy–Schwarz):**
   Instead of bounding $z^2 \le \frac{p}{r^2} c_U^{\mathsf T} A_U^2 c_U$ (uniform average $\frac{k}{r^6}\operatorname{tr}(A_U^2)$, computed in $O(k^3)$), we derandomize the quartic potential $\lambda S(\varepsilon) + z(\varepsilon)^2$ **directly and exactly** via conditional expectations! Maintaining $Z_i = \sum_{a < b < i} (A_U)_{ab} \varepsilon_a \varepsilon_b$ and the length-$k$ future-weight vector $W_{i, b} = \sum_{a < i} (A_U)_{ab} \varepsilon_a$ ($b \ge i$), the exact conditional expectation
   $$\Psi_i(\varepsilon_1, \dots, \varepsilon_i) = \frac{\lambda}{r^2}\bigl(\operatorname{tr}(M_U) + 2 M_{\le i}\bigr) + \frac{4}{r^6}\!\left(Z_i^2 + \sum_{b > i} W_{i, b}^2 + \sum_{i < a < b} (A_U)_{ab}^2\right)$$
   satisfies the exact algebraic telescoping identity
   $$\Psi_i - \Psi_{i-1} = \frac{2 \varepsilon_i}{r^6}\Bigl(\lambda r^4 R_i + 4(Z_{i-1} B_i + C_i)\Bigr),$$
   where $R_i = \sum_{a < i} (M_U)_{ai}\varepsilon_a$, $B_i = W_{i-1, i}$, and $C_i = \sum_{b > i} (A_U)_{ib} W_{i-1, b}$.
   - Per-insertion sign selection drops from **$O(k^3)$ to $O(k^2)$**!
   - The uniform average of $z^2$ drops from $\frac{k}{r^6}\operatorname{tr}(A_U^2)$ to $\frac{2}{r^6}\operatorname{tr}(A_U^2)$ — a factor of **$k/2$ sharper**, yielding $\frac{2\operatorname{tr}(A_U^2)}{r^6} \le \frac{2(d-2)}{(d-1)^2} \frac{p^2}{c} \le \frac{4}{9c} p^2$ at every nonfinal insertion ($d \ge 4$) and vanishing as $O(1/d)$ for large $d$!
   - **Proved in full generality for ALL $k, M, A$ in Lean 4.36.0** (`quartic_cond_exp_step_identity`, `quartic_cond_exp_telescoping_bound`).

2. **New Universal Deterministic Bound Below $\sqrt{5(d-1)}$ for ALL $d \ge 3$:**
   Using exact 1-line homogeneous quartic SOS certificates (zero case splits!) for $Q_0(u), Q_1(u) \ge 0$ on all $u \ge 0$, our deterministic polynomial-time algorithm achieves:
   - **Universal ALL $d \ge 3$:**
     $$\|A_s\| < \sqrt{\frac{39}{8}(d-1)} = \frac{\sqrt{78}}{4}\sqrt{d-1} \approx \mathbf{2.20794}\sqrt{d-1}$$
     with $(\tau, \lambda, \kappa, \beta) = (\frac{17}{5}, \frac{1}{2}, \frac{101}{50}, 3)$, $G_0 h_0 = \frac{235792}{235755} > 1$, $S_{\mathrm{fin}}(d=4) < 0.946 < 1$, and $d=3$ base $3^2 < \frac{39}{4}$.
   - **Fast Universal ALL $d \ge 3$:** at $c = \frac{49}{10} = 4.9$ ($\|A_s\| < \sqrt{4.9(d-1)} \approx 2.21359\sqrt{d-1}$), the same $(\tau, \lambda, \kappa, \beta)$ gives $\gamma = \frac{471311}{468195} > 1.00665$ and **$\le 108 n$ nonfinal insertions** ($4.3\times$ fewer updates than Beiruty while beating $\sqrt{5}$!).
   - **Even WITHOUT changing Beiruty's quadratic $C_U(\lambda)$ rule ($\alpha = 1$):** tuning $(\tau, \lambda, \kappa, \beta) = (\frac{17}{5}, \frac{4}{5}, \frac{373}{200}, 3)$ already beats $\sqrt{5(d-1)}$ down to $\|A_s\| < \sqrt{\frac{99}{20}(d-1)} \approx 2.22486\sqrt{d-1}$ (`beiruty_cs_improved_c99_20_cert`).

3. **10x–20x Speedup in Guaranteed Update Count at Beiruty's Own Radius $r = \sqrt{5(d-1)}$:**
   Combining our exact quartic SOS analysis with the sharp handshaking bound $e_K \le \frac{d}{2}|K| \le \frac{2}{3}(d-1)|K|$ ($d \ge 4$, sharpening Beiruty's $e_K \le (d-1)|K|$ by $3/2$):
   - **Keeping Beiruty's own quadratic $C_U(\lambda)$ rule ($\alpha = 1$):** $(\tau, \lambda, \kappa, \beta) = (\frac{17}{5}, \frac{17}{20}, \frac{187}{100}, 3)$ boosts $\gamma$ from $\frac{901}{900} \approx 1.00111$ to **$\frac{101661}{100000} > 1.0166$**, slashing nonfinal insertions from $465 n$ down to **$\le 44 n$** ($>10.5\times$ speedup).
   - **With our quartic conditional-expectation rule ($\alpha = 4/9$):** $(\tau, \lambda, \kappa, \beta) = (\frac{69}{20}, \frac{9}{20}, \frac{103}{50}, 3)$ boosts $\gamma$ to **$\frac{413001}{400000} > 1.0325$** ($29\times$ larger exponential margin!), slashing nonfinal insertions from $465 n$ down to **$\le 24 n$** (**$\approx 20\times$ speedup**).

4. **Exact Large-$d$ Sharp Threshold $c_\infty^* \in \mathbb{Q}(\sqrt{2})$ and Concrete Large-$d$ Bounds:**
   As $d \to \infty$, $\alpha(d) = \frac{2(d-2)}{(d-1)^2} \to 0$, so taking $\lambda_d = (d-1)^{-1/2}$ drives $|z|/p \to 0$ deterministically. The exact sharp asymptotic threshold of the framework is
   $$c_\infty^* = \frac{5 + 4\sqrt{2} + \sqrt{33 + 24\sqrt{2}}}{4} \approx 4.7096524746, \qquad \sqrt{c_\infty^*} \approx \mathbf{2.17017337},$$
   the unique root $> 4$ of
   $$4c^4 - 20c^3 + 5c^2 + 2c + 1 = \bigl(2c^2 - (5+4\sqrt{2})c + (3+2\sqrt{2})\bigr)\bigl(2c^2 - (5-4\sqrt{2})c + (3-2\sqrt{2})\bigr).$$
   Concretely, we certify:
   - **All $d \ge 25$:** $\|A_s\| < \sqrt{\frac{24}{5}(d-1)} \approx 2.19089\sqrt{d-1}$ ($\lambda = \frac{13}{100}, \kappa = \frac{221}{100}$),
   - **All $d \ge 200$:** $\|A_s\| < \frac{\sqrt{19}}{2}\sqrt{d-1} \approx 2.17945\sqrt{d-1}$ ($\lambda = \frac{1}{20}, \kappa = \frac{233}{100}$).

5. **Exact Sharp Universal Bound for ALL Triangle-Free Graphs ($d \ge 3$) & Universal $\tau^* = 2 + \sqrt{2}$ Law:**
   When $G$ is triangle-free (including non-bipartite expanders and high-chromatic triangle-free graphs like Grötzsch $M_4$, $C_5 \square C_4$, and triangle-free circulants where Xu's bipartite algorithm does not apply), $A_U = 0$ identically at **both** insertions and deletions ($z = 0$ unconditionally), upgrading deletion to $ab > G_\tau^{\mathrm{TF}}(p) = \frac{(1-p)\tau - 1}{(1-p)^2}$ and removing $A_U$ completely ($C_U = M_U$).
   - **Exact sharp threshold:**
     $$c_{\mathrm{TF}}^* = \frac{(3+2\sqrt{2})\bigl(1 + \sqrt{8\sqrt{2}-11}\bigr)}{2} \approx 4.5464554447, \qquad \sqrt{c_{\mathrm{TF}}^*} \approx \mathbf{2.13224188},$$
     unique root $> 4$ of $c^4 - 6c^3 + 7c^2 - 2c + 1 = \bigl(c^2 - (3+2\sqrt{2})c + (3+2\sqrt{2})\bigr)\bigl(c^2 - (3-2\sqrt{2})c + (3-2\sqrt{2})\bigr)$.
   - **Universal Triangle-Free Theorem (ALL $d \ge 3$):** With $c = \frac{91}{20} = 4.55$, $\tau = \frac{17}{5}$, $\beta = 3$, every triangle-free graph of maximum degree $d \ge 3$ is deterministically signed in polynomial time with
     $$\|A_s\| < \sqrt{\frac{91}{20}(d-1)} \approx \mathbf{2.13307}\sqrt{d-1}$$
     (with $G_0^{\mathrm{TF}} h_0^{\mathrm{TF}} = \frac{1996401}{1994485} > 1$, $S_{\mathrm{fin}}(d=4) = \frac{272}{273} < 1$, and $d=3$ base $9 < \frac{91}{10}$).
   - **Universal $\tau^* = 2 + \sqrt{2}$ Phenomenon:** Remarkably, **both** $c_\infty^*$ and $c_{\mathrm{TF}}^*$ are attained at the exact same irrational insertion threshold $\tau^* = 2 + \sqrt{2} \approx 3.41421356$, and both minimal polynomials factor over $\mathbb{Z}[\sqrt{2}]$ with constant term $(1+\sqrt{2})^2 = 3+2\sqrt{2}$ (Beiruty's earlier radius-squared!).

---

## 2. Quantitative Comparison Table

| Regime / Algorithm | Radius-Squared $c$ | Norm Constant $\sqrt{c}$ | Rule ($\alpha$) | $(\tau, \lambda, \kappa, \beta)$ | $\gamma = G_0 h_0$ | Nonfinal $I/n$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Beiruty (`arXiv:2612.00571`, Thm 1) | $5$ | $2.23607$ | C–S ($\alpha=1$) | $(\frac{10}{3}, 2, \frac{151}{90}, 2\text{ or }3)$ | $1.00111$ | $\le 465$ ($405$) |
| Beiruty $c=5$ + Optimized C–S | $5$ | $2.23607$ | C–S ($\alpha=1$) | $(\frac{17}{5}, \frac{17}{20}, \frac{187}{100}, 3)$ | $1.01661$ | **$\le 44$** |
| Beiruty $c=5$ + **Quartic CE** | $5$ | $2.23607$ | Quartic ($\frac{4}{9}$) | $(\frac{69}{20}, \frac{9}{20}, \frac{103}{50}, 3)$ | $1.03250$ | **$\le 24$** |
| Optimized C–S (ALL $d \ge 3$) | $\frac{99}{20} = 4.95$ | $2.22486$ | C–S ($\alpha=1$) | $(\frac{17}{5}, \frac{4}{5}, \frac{373}{200}, 3)$ | $1.00317$ | $\le 227$ |
| **Quartic CE Fast (ALL $d \ge 3$)** | $\frac{49}{10} = 4.90$ | $2.21359$ | Quartic ($\frac{4}{9}$) | $(\frac{17}{5}, \frac{1}{2}, \frac{101}{50}, 3)$ | $1.00666$ | **$\le 108$** |
| **Quartic CE Universal (ALL $d \ge 3$)** | **$\frac{39}{8} = 4.875$** | **$2.20794$** | Quartic ($\frac{4}{9}$) | $(\frac{17}{5}, \frac{1}{2}, \frac{101}{50}, 3)$ | $1.00016$ | $O(n)$ |
| **Quartic CE Large-$d$ ($d \ge 25$)** | $\frac{24}{5} = 4.80$ | $2.19089$ | Quartic ($\frac{23}{288}$) | $(\frac{17}{5}, \frac{13}{100}, \frac{221}{100}, 3)$ | $1.00161$ | $O(n)$ |
| **Quartic CE Large-$d$ ($d \ge 200$)** | $\frac{19}{4} = 4.75$ | $2.17945$ | Quartic ($\frac{396}{39601}$) | $(\frac{17}{5}, \frac{1}{20}, \frac{233}{100}, 3)$ | $1.00228$ | $O(n)$ |
| **Quartic CE Asymptotic ($d \to \infty$)** | $c_\infty^* \approx 4.70965$ | **$2.17017$** | Quartic ($\to 0$) | $(2+\sqrt{2}, d^{-1/2}, -, -)$ | $> 1$ | $O(n)$ |
| **Triangle-Free Universal (ALL $d \ge 3$)** | **$\frac{91}{20} = 4.55$** | **$2.13307$** | $C_U = M_U$ ($0$) | $(\frac{17}{5}, -, \frac{12}{5}, 3)$ | $1.00096$ | $O(n)$ |
| **Triangle-Free Sharp Limit** | $c_{\mathrm{TF}}^* \approx 4.54646$ | **$2.13224$** | $C_U = M_U$ ($0$) | $(2+\sqrt{2}, -, -, -)$ | $> 1$ | $O(n)$ |

---

## 3. End-to-End Exact $\mathbb{Q}$ Verification & Lean 4.36.0 Formalization

- **Zero-Float Python Verifier (`python -W error src/verify_bilu_linial_signings_sharp.py`):**
  - Symbolically verifies all 14 quartic SOS identities coefficient-by-coefficient over $\mathbb{Q}$, plus all 8 regime endpoint, derivative, and boundary ($d=3, 4$) checks.
  - Verifies both $\mathbb{Q}(\sqrt{2})$ minimal polynomial factorizations and rational brackets (`4.7096 < c_inf* < 4.7097`, `4.5464 < c_TF* < 4.5465`).
  - Runs the **exact zero-float deterministic algorithm** end-to-end on 11 benchmark graphs ($K_5, K_6, K_7, K_8$, $\mathrm{Circ}(10, \{1,2\})$, $\mathrm{Circ}(12, \{1,2,6\})$ at $c = 39/8$; and non-bipartite triangle-free Grötzsch $M_4$, $C_5 \square C_4$, $\mathrm{Circ}(11, \{1,3\})$ plus $K_{4,4}, K_{5,5}$ at $c = 91/20$), auditing exact equality of $\Psi_i$ against exhaustive $2^{k-i}$ uniform averaging at every insertion step ($k \le 7$) and certifying $r^2 I - A_s^2 \succ 0$ via exact unpivoted Sylvester pivots.
  - Result: `OVERALL: ALL PASS`, SHA-256 `436366bfefec90db7162f8265f637bcdc84d46d5c31876eeb233c13d1e7fb3f2`.
- **Lean 4.36.0 Proof (`lean -DwarningAsError=true lean/BiluLinialSigningsSharp.lean`):**
  - **`20/20` public theorems**, zero external imports, `LEAN_EXIT=0` (`3.77s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`19` `[propext, Quot.sound]`, `1` zero-axiom!).
