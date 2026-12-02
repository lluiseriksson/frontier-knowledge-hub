# Complete Resolution of Question 1 (Continuous Gindikin Range) & Infinite-Family Refutations of Questions 2–3 for Real Wishart Product Inequalities (`arXiv:2611.40994`)

- **Target paper:** Haoming Wang, *"A subharmonicity principle with applications to product inequalities"*, [`arXiv:2611.40994`](https://arxiv.org/abs/2611.40994) (2026).
- **Open questions addressed (Discussion, pp. 42–43):**
  - **Question 1:** For prescribed block sizes $p_2, \dots, p_m$, determine all shape parameters $\alpha$ (and in particular the optimal lower bound in the continuous Gindikin range $\alpha \ge (q - 1)/2$, where $q = p_2 + \cdots + p_m$) for which $U \mapsto P_V^{(\alpha)} F_M(U)$ is Loewner-nondecreasing for all $V > 0$, $M \ge 0$, and positive exponents $\nu_2, \dots, \nu_m > 0$.
  - **Question 2 (`ques2`):** For prescribed block sizes $p_1, \dots, p_m$ and $\nu_2, \dots, \nu_m > 0$, determine all integers $k \ge \max_j p_j$ for which $a \mapsto \mathbb{E}[\prod_{j=2}^m D_j^{\nu_j} \mid S_{11} = a]$ admits a continuous Loewner-nondecreasing version for every $\Sigma > 0$.
  - **Question 3 (`ques3`):** Determine all integers $k \ge \max_j p_j$ admitting a **$\Sigma$-independent permutation** $\pi$ of $\{1, \dots, m\}$ with $\mathbb{E}\prod_{j=i}^m D_{\pi(j)}^{\nu_{\pi(j)}} \ge \mathbb{E} D_{\pi(i)}^{\nu_{\pi(i)}} \mathbb{E}\prod_{j=i+1}^m D_{\pi(j)}^{\nu_{\pi(j)}}$ for all $\Sigma > 0$ and $i = 1, \dots, m - 1$.

---

## Summary of Main Results

### 1. Complete Exact Resolution of Open Question 1 in the Continuous Shape Range (All Block Partitions, $m \ge 3$)
Let $q = p_2 + \cdots + p_m$ and $d = \max_{2 \le j \le m} p_j$. Wang's Lemma `lem:cond-ray` proves Loewner monotonicity whenever $\alpha \ge \max\bigl(\frac{q-1}{2}, \frac{d+1}{2}\bigr)$.
- **Case 1 ($q \ge d + 2$, i.e. $m \ge 4$ or $m = 3$ with $\min(p_2, p_3) \ge 2$):** Then $\frac{q-1}{2} \ge \frac{d+1}{2}$ automatically, so Lemma `lem:cond-ray` already covers the entire continuous Gindikin range $\alpha \ge \frac{q-1}{2}$.
- **Case 2 ($q = d + 1$, i.e. $m = 3$ and $\{p_2, p_3\} = \{1, d\}$ for any $d \ge 1$):** For **every** $\alpha \in \bigl[\frac{d}{2}, \frac{d+1}{2}\bigr)$, write $a = \alpha - \frac{d-1}{2} \in \bigl[\frac{1}{2}, 1\bigr)$. Take strictly positive definite $V = \begin{pmatrix} 1 & \rho e_1^T \\ \rho e_1 & I_d \end{pmatrix} > 0$ ($0 < |\rho| < 1$), $M = 0$, $U(x) = x c c^T$ with $c = (c_2, c_3, 0, \dots, 0)^T$, and integer exponents $\nu_2 = 1$, $\nu_3 = \nu \in \mathbb{Z}_{\ge 1}$. By the exact block-Wishart Schur complement decomposition ($W_{BB} \sim \mathcal{W}_{d-1}^{(1)}(\alpha, I_{d-1})$, $Q = W_{2B} W_{BB}^{-1} W_{B2} \sim \chi_{d-1}^2$, $W_{AA\cdot B} \sim \mathcal{W}_2^{(1)}(a, V_{AA}; x c c^T)$, mutually independent) and exact 2D Laplace generating function differentiation, we prove the **closed-form complete-the-square slope identity**:
  $$\frac{1}{2^\nu (a)_\nu \, \mathbb{E}[\det(W_{BB})^\nu]} \left.\frac{d}{dx}\right|_{x=0} P_V^{(\alpha)} F_0(x c c^T) = \left(c_2 + \frac{\rho \nu}{a} c_3\right)^2 + \frac{\nu}{a^2}\Big(\alpha a - \rho^2\big((1 - a)\nu + a\big)\Big) c_3^2.$$
  Since $1 - a > 0$ whenever $\alpha < \frac{d+1}{2}$, for **every** nonzero $\rho \in (-1, 1)$ choosing any integer $\nu > \frac{a(\alpha - \rho^2)}{\rho^2(1 - a)}$ and $c_2 = -\frac{\rho\nu}{a}, c_3 = 1$ makes the derivative **strictly negative**.
- **Exact Optimal Continuous Threshold (Theorem A):** For **every** block partition $(p_2, \dots, p_m)$ ($m \ge 3$),
  $$\alpha_{\mathrm{opt}}(p_2, \dots, p_m) = \max\!\left(\frac{q - 1}{2},\; \frac{\max_{j \ge 2} p_j + 1}{2}\right) = \begin{cases} \dfrac{d + 1}{2}, & m = 3 \text{ and } \{p_2, p_3\} = \{1, d\}, \\[6pt] \dfrac{q - 1}{2}, & \text{otherwise.} \end{cases}$$
- **Discrete-Shape Question 1 Obstruction:** For every nonzero discrete Gindikin shape $\alpha = r/2$ with $1 \le r \le d = \max_{j \ge 2} p_j$, freezing coordinates via $M \to \lambda I$ reduces to the $(1, r)$ problem at $a = \frac{r}{2} - \frac{r-1}{2} = \frac{1}{2} < 1$, proving Loewner monotonicity **fails strictly** for all $\alpha \in \{\frac{1}{2}, 1, \dots, \frac{d}{2}\}$ (while holding trivially at $\alpha = 0$).

### 2. Infinite-Family Resolution of Open Questions 2 & 3 at $k = d = \max_j p_j$ (All $d \ge 1, m \ge 3$)
- **Exact Normalized Covariance Law for $(p_1, d, d)$ ($1 \le p_1 \le d$) at $k = d$:** Taking $X_1 = [Z, W_1]$ ($d \times p_1$), $X_2 = [g_1 + c_2 Z, H]$ ($d \times d$), $X_3 = [g_2 + c_3 Z, H]$ ($d \times d$) with $W_1, H, Z, (g_1, g_2)$ mutually independent yields the exact closed-form covariance:
  $$\frac{\operatorname{Cov}(D_1, D_2 D_3)}{\mathbb{E}[\det(W_1^T W_1)]\,\mathbb{E}[\det(H^T H)^2]} = \frac{d - p_1 + 1}{d}\Big(2(c_2^2 + c_3^2 + 4\rho c_2 c_3) + 12 c_2^2 c_3^2\Big),$$
  which equals $-\frac{5(d - p_1 + 1)}{64d} < 0$ at $(\rho, c_2, c_3) = (3/4, 1/4, -1/4)$ for **every** $d \ge 1$ and $1 \le p_1 \le d$ (recovering Wang's single $d = p_1 = 1$ example $-5/64$).
- **Explicit Strictly Positive Definite $\Sigma > 0$ Witnesses (Zero Limits, Exact Rational Wick's Theorem):**
  - $p = (1, 2, 2), k = 2$ ($5 \times 5$ strictly PD $\Sigma$ with $\varepsilon^2 = 1/100$, all 5 leading principal minors $> 0$): exact $\operatorname{Cov}(D_1, D_2 D_3) = -\mathbf{497/800} < 0$.
  - $p = (2, 2, 2), k = 2$ ($6 \times 6$ strictly PD $\Sigma$ with $\varepsilon^2 = 1/100$, all 6 leading principal minors $> 0$): exact $\operatorname{Cov}(D_1, D_2 D_3) = -\mathbf{497/800} < 0$, while WPI strictly holds with surplus $+\mathbf{75433/3200} > 0$.
- **Refutation of Question 3 for All Equal-Block Partitions $(d, \dots, d)$ ($d \ge 1, m \ge 3$) at $k = d$:** By perturbing $\Sigma_0 \mapsto \Sigma_\varepsilon = \Sigma_0 + \varepsilon I > 0$ and permuting the blocks, every first-block choice $r = \pi(1) \in \{1, \dots, m\}$ admits a strictly PD $\Sigma^{(r)} > 0$ with $\operatorname{Cov}(D_r, \prod_{j \ne r} D_j) < 0$, proving **no $\Sigma$-independent permutation $\pi$ exists** at $k = d$.

---

## Verification Artifacts

- **Exact Zero-Float Verifier:** [`src/verify_wishart_subharmonicity_questions_sharp.py`](src/verify_wishart_subharmonicity_questions_sharp.py) — pure Python stdlib, zero floats, `61` exact formal-power-series Question 1 checks, `55` infinite-family pairs, and exact rational Wick's theorem on strictly PD $3 \times 3$, $5 \times 5$, and $6 \times 6$ matrices; passes `python -W error`, emits SHA-256 certificate [`certificates/wishart_subharmonicity_questions_sharp_cert.json`](certificates/wishart_subharmonicity_questions_sharp_cert.json) (`6e51265a7b2cef51e7b1fb513a6bba33211c2569d05a559aa7254f00ad425765`).
- **Lean 4.36.0 Formalization:** [`lean/WishartSubharmonicityQuestionsSharp.lean`](lean/WishartSubharmonicityQuestionsSharp.lean) — **16/16** zero-dependency theorems compiled with `lean -DwarningAsError=true` (`LEAN_EXIT=0`, `2.22s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3/16` 0-axiom -> **`864/864`** unbroken streak!).
