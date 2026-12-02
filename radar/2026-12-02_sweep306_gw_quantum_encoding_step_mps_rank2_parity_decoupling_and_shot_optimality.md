# Sweep #306 — Encoding Gravitational Waves on Quantum Computers (User-Shared #36/36): Exact Step-MPS Rank-2 & Subsolar 478 Parity Decoupling, 91-96% Shot-Noise Limit, and f^{7/12} Optimal Preconditioning (`arXiv:2611.41854`)

- **Date (UTC):** 2026-12-02T11:51:00Z
- **Original author(s):** Hong Qi ([arXiv:2611.41854](https://arxiv.org/abs/2611.41854))
- **Contribution:** `contributions/2026-12-02_gw-quantum-encoding-step-mps-rank2-parity-decoupling-and-f7-over-12-shot-optimality` (#286)
- **Verification:** Python `0/0/0` (`a783855733d4117e`), Lean 4.36.0 `6/6` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact Binary Step-Function MPS Schmidt-Rank Theorem & Subsolar Parity Decoupling:** proves $\mathrm{rank}_k(\mathbf{1}_{[0,N_L)}) = 1$ iff $N_L < 2^{n-k}$ or $2^{n-k} \mid N_L$ and $2$ otherwise, explaining both 13-CNOT circuits analytically: GW170817 ($n=8, N_L=135$ odd $\to 2\cdot 8-3=13$) and Subsolar ($n=9, N_L=478=2\cdot 239$ even, $v_2(478)=1 \to [2^7,1]$ exact trailing $\chi=1$ decoupling $\to 2(9-1)-3=13$).
  - **Kantorovich Bound & Zero-Pulse Virtual-$Z$ Linear Residual Phase:** proves $F \ge 4R/(R+1)^2$ ($50800/51529 > 0.9858$ at $R=1.27$) and shows linear residual phase $e^{i(\phi_0+\omega j)}$ preserves $\chi \le 2$ with 0 CZ / 0 $\sqrt{X}$ pulses via virtual-$Z$ gates.
  - **Multinomial Shot-Noise Law & $f^{7/12}$ Optimal Preconditioning:** proves $\mathbb{E}[1-F_{\mathrm{node}}] = \frac{1}{4S}\sum q_j(1-q_j)/p_j$, showing IBM Heron $F_{\mathrm{node}}$ (`0.9978`/`0.9924`/`0.9980`) is `91%-96%` shot-noise limited, and derives Cauchy–Schwarz optimal $w_j^{\mathrm{opt}} = F_j^{7/12}$ (`2.33x-4.38x` fewer shots than $F_j^{7/6}$), plus depolarizing echo conservative bias $F_{\mathrm{true}} = F_{\mathrm{exp}} + (1-F_{\mathrm{exp}})2^{-n}$.
