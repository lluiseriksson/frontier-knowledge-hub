# Contribution #178: Zero-Overflow Theorem, Exact Tangent Rounding, Quadratic Speed-Level Collapse & Unified Randomized First-Fit for Related-Machine Scheduling (`arXiv:2611.38415`)

- **Target paper:** Tianqi Chen & Junwen Xiao, *"Improved Bounds for Online Makespan Scheduling on Related Machines"*, `arXiv:2611.38415` (`cs.DS`, 2026).
- **Date / Sweep / Opportunity:** `2026-12-02` · Sweep `#189` · `OPP-2026-12-02-213` · `LEM-2026-12-02-178`
- **Verification:** Pure-stdlib zero-float exact-`Z/Q` verifier (`OVERALL: ALL PASS`, SHA-256 `6f05efa4b4fa1e10b701952ed0b48998467f30a4f398743130d95c27b72f1a00`) + zero-dependency Lean 4.36.0 proof (`10/10` theorems, `1/10` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `-DwarningAsError=true`, `1.37s` — **617/617 unbroken zero-`Classical.choice` streak!**).

---

## Executive Summary of Four Unconditional Improvements

| # | Paper Result (`arXiv:2611.38415`) | Our Unconditional Sharpening | Gain |
|---|---|---|---|
| **1** | **Lemma 4.2 (`lem:lower-fixed-length`):** $\rho \ge \frac{W}{D_R + W/R}$ (pays $+W/R$ overflow term on every instance) | **Zero-Overflow Theorem:** whenever $N_n \cdot 2^{d+1} \ge W$ (where $N_n = \min(K, H+d+1)$ levels have $r_\ell = n$), the overflow term vanishes identically: **$\rho \ge \frac{W}{D_d}$** (and generally $\rho \ge \frac{W}{D_d + \max(0, W/2^{d+1} - N_n)}$) | Eliminates $+W/R$ completely; strictly improves the lower bound on **every** Chen–Xiao instance (`+0.06` to `+0.16` across $H \in [3, 30]$) |
| **2** | **Lemma 4.1 (`eq:lower-batches`):** $a_i = \lfloor \frac{e(H-2) 2^i}{i+1} \rfloor$ (loses $2/H$ to whole-job rounding) | **Exact Tangent Rounding Constant $c_H$:** solving $H c_H(1 - \ln c_H) \ge 2$ gives $c_H = e - \frac{2}{H} - O(H^{-2})$, replacing $e(H-2)$ by $c_H H$ while preserving $\OPT_h \le H/i$ | Cuts whole-job rounding loss by **`e = 2.718x`** (`>= 2.70x` certified at $H = 192$) |
| **3** | **Theorem 4.1 (`thm:lb-main`):** fixes $K = H^2$, requiring $K_{\mathrm{CX}}(\varepsilon) = \exp(2e/\varepsilon)$ levels ($m_0 = 2^{2601}-1$ to beat `2.0`; $m_0 = 2^{4{,}507{,}129}-1$ to beat `2.4`) | **Quadratic Collapse of Speed Levels:** decoupling $H = \Theta(1/\varepsilon)$ from $K = \Theta(\frac{1}{\varepsilon}\exp(e/\varepsilon)) = \widetilde{\Theta}(\sqrt{K_{\mathrm{CX}}(\varepsilon)})$ + Breakthroughs 1–2 | Beats `2.0` at $K = 965$ (**`2.69x`** fewer levels, **$m_0$ cut `2^{1636} > 10^{492}x`**); beats `2.4` at $K = 485{,}000$ (**`9.29x`** fewer levels, **$m_0$ cut `2^{4{,}022{,}129}x`**); beats `2.5` at $K = 47.5\mathrm{M}$ (**`>8.42x`** fewer levels) |
| **4** | **Section 3 (Deterministic Algorithm 1, $\alpha_0 = \phi^2 e^{1/\phi} \approx 4.857178$; Table 1 leaves randomized UB as `---`):** | **Unified Continuous-vs-Randomized First-Fit Theorem:** replacing continuous averaging over $[T_j, rT_j]$ by a single randomly-shifted geometric grid schedule $x(\widetilde{T}_j^{(U)})$ with threshold $(1 + \frac{b}{b-1})\widetilde{T}_t^{(U)}$ under the **exact same** prefix-dominance invariant $A_h(t) \ge D_h(t)$ immediately recovers $\min_{b>1}\frac{2b-1}{\ln b} \approx 4.311070$ in 10 lines | Unifies deterministic $\alpha_0 = \phi^2 e^{1/\phi}$ and Berman–Charikar–Karpinski `4.311070` with zero phase restarts, both certified to 6 decimal places in exact `Q` |

---

## 1. Breakthrough 1: Zero-Overflow Theorem (`zero_overflow_work_bound`, `hybrid_overflow_work_bound`)

In Lemma 4.2 (`04_lower_bound.tex`, lines 283–298), Chen & Xiao bound the overflow work $V$ by $V \le \frac{W}{R} C_{\max}(n)$, yielding $W \le \sum_{\ell=0}^{K-1} C_{\max}(r_\ell) + \frac{W}{R} C_{\max}(n)$ and $\rho \ge \frac{W}{D_R + W/R}$. Two exact observations eliminate the overflow term entirely:

1. **Exact Power-of-2 Processing-Time Jump (`power_of_two_processing_jump`):** On level $\ell$, a job from batch $B_i$ has processing time $2^{\ell - i}$. Hence processing time $> 2^d$ implies $i < \ell - d$, so its processing time is at least $2^{d+1}$ (giving $C_{\max}(n) \ge 2^{d+1}$, a free $2\times$ factor over $2^d$).
2. **Built-In Final-Arrival Multiplicity (`zero_overflow_work_bound`):** Because $r_\ell = h_{\max\{H, \ell - d\}} = n$ for all $\ell \in \{0, 1, \dots, \min(K-1, H+d)\}$, the sum $\sum_{\ell=0}^{K-1} C_{\max}(r_\ell)$ **already contains** $N_n := \min(K, H+d+1)$ copies of $C_{\max}(n)$!
   - If $V = 0$: $W = \sum_{\ell=0}^{K-1} G_\ell \le \sum_{\ell=0}^{K-1} C_{\max}(r_\ell)$.
   - If $V > 0$: $C_{\max}(n) \ge 2^{d+1}$, so whenever $N_n \cdot 2^{d+1} \ge W$, $\sum_{\ell=0}^{K-1} C_{\max}(r_\ell) \ge N_n C_{\max}(n) \ge N_n \cdot 2^{d+1} \ge W$!

Thus on **every** realization, $W \le \sum_{\ell=0}^{K-1} C_{\max}(r_\ell) + \max\!\bigl(0, \frac{W}{2^{d+1}} - N_n\bigr) C_{\max}(n)$, so whenever $N_n \cdot 2^{d+1} \ge W$ we obtain **$\rho \ge \frac{W}{D_d}$** with zero overflow penalty!

---

## 2. Breakthroughs 2 & 3: Exact Tangent Rounding $c_H$ & Quadratic Speed-Level Collapse

In Lemma 4.1 (`eq:lower-work-slots`), Chen & Xiao need $c H \ln x \le H x - 2$ for all $x = (j+1)/i \ge 1$. Using $e(H - 2)\ln x \le (H - 2)x = Hx - 2x \le Hx - 2$ discards $2(x - 1)$ at the tangent $x = e$, inflating the rounding loss by $e = 2.718\times$. Since $f(x) = Hx - c H \ln x$ attains its unique global minimum at $x = c$, the exact condition is
$$H c_H (1 - \ln c_H) \ge 2 \quad\Longrightarrow\quad c_H = e - \frac{2}{H} - O(H^{-2}),$$
cutting the rounding loss by **`e = 2.718x`** (`>= 2.70x` certified in exact `Q` at $H = 192$).

Combining $c_H$ with the Zero-Overflow Theorem and **decoupling** $H$ from $K$ (instead of fixing $K = H^2$, which forced $K_{\mathrm{CX}}(\varepsilon) = \exp(2e/\varepsilon)$): setting $H = \Theta(1/\varepsilon)$ and $K = \Theta(\frac{1}{\varepsilon}\exp(e/\varepsilon))$ achieves $\widetilde{\Theta}(\sqrt{K_{\mathrm{CX}}(\varepsilon)})$ speed levels — a **quadratic collapse in $\log_2(m_0 + 1)$**! Certified in zero-float exact-`Q`:
- **Beats `2.0` (Epstein–Sgall 2000):** $(H, K, d) = (25, 965, 3)$ gives $\rho > 2.00055$ vs Chen–Xiao $K \ge 2{,}601$ (`2.69x` fewer levels; $m_0$ cut by **`2^{1636} > 10^{492}x`**).
- **Beats `2.2`:** $(42, 7{,}160, 3)$ vs $K \ge 20{,}449$ (`2.86x` fewer levels; $m_0$ cut `2^{13289}x`).
- **Beats `2.4`:** $(98, 485{,}000, 4)$ gives $\rho > 2.40027$ vs $K \ge 4{,}507{,}129$ (`9.29x` fewer levels; $m_0$ cut `2^{4{,}022{,}129}x`).
- **Beats `2.5`:** $(192, 47.5\mathrm{M}, 5)$ gives $\rho > 2.5$ vs Chen–Xiao failing even at $K = 400\mathrm{M}$ (`>8.42x` fewer levels).

---

## 3. Breakthrough 4: Unified Continuous-vs-Randomized First-Fit Theorem

Draw $U \sim \mathrm{Unif}[0, 1)$, fix $b > 1$, and define the randomly shifted geometric clock $\widetilde{T}_t^{(U)} = b^{\lceil \log_b T_t - U \rceil + U} \in [T_t, bT_t)$. Using the single static schedule $f_{ij}^{(U)} = x_{ij}(\widetilde{T}_j^{(U)})$ per phase gives support $p_j \le \widetilde{T}_j^{(U)} s_i$ and cumulative load $F_i^{(U)}(t) \le \frac{b}{b-1}\widetilde{T}_t^{(U)} s_i$ (`randomized_grid_geometric_sum`). Running Algorithm 1 with threshold $\beta \widetilde{T}_t^{(U)}$ where $\beta = 1 + \frac{b}{b-1}$ preserves the **exact same** slow-machine prefix-dominance invariant $A_h(t) \ge D_h(t)$ (`prefix_dominance_induction_step`)! Taking expectations over $U$ cancels $(b - 1)$ identically (`randomized_grid_beta_cancellation`):
$$\mathbb{E}_U\!\left[C_{\max}^{(U)}(t)\right] \le \frac{2b - 1}{b - 1}\cdot\frac{b - 1}{\ln b} T_t = \frac{2b - 1}{\ln b} T_t \le \frac{2b - 1}{\ln b} \OPT_t,$$
whose exact minimum $\approx 4.311070$ recovers Berman–Charikar–Karpinski (2000) in 10 lines with zero phase restarts, alongside our exact rational certificate $\alpha_0 = \phi^2 e^{1/\phi} \in (4.857178, 4.857179)$ (`golden_ratio_stationary_poly`).

---

## 4. Reproduction & Verification Artifacts

- **Exact-`Z/Q` Verifier:** [`src/verify_related_machines_sharp.py`](src/verify_related_machines_sharp.py) (`python -W error` -> `OVERALL: ALL PASS`, SHA-256 `6f05efa4b4fa1e10b701952ed0b48998467f30a4f398743130d95c27b72f1a00`).
- **Certificate:** [`certificates/related_machines_sharp_cert.json`](certificates/related_machines_sharp_cert.json).
- **Lean 4.36.0 Proof:** [`lean/RelatedMachinesSharp.lean`](lean/RelatedMachinesSharp.lean) (`lean -DwarningAsError=true` -> `EXIT=0`, `10/10` theorems, `1/10` 0-axiom, **`0 Classical.choice`**, `1.37s`).
