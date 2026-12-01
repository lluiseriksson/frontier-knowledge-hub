# Frontier Radar #66 (Sweep #66) — Gauge Fields in NN-FT (`arXiv:2611.36751v1`, Direct User Intake): Sharp-Ball OS-RP Failure, All-$d$ Cumulants ($d=6$ Min & $\kappa_6 = 60/N^2$), Strict Wilson-Loop Monotonicity, & Spin-2 Conformal No-Go + TT Graviton Projector

- **Date:** 2026-12-01
- **Sweep:** `#66` (`Contribution #76`, `OPP-2026-12-01-84`)
- **Primary Source:** C. Ferko, D. C. Hackett, J. Halverson, *Gauge Fields in Neural Network Field Theory*, [`arXiv:2611.36751v1`](https://arxiv.org/abs/2611.36751v1) (direct user intake from Lluis).
- **Package:** [`contributions/2026-12-01_nnft-gauge-fields-os-rp-nogo-all-d-cumulants-wilson-and-spin2/NOTE.md`](../contributions/2026-12-01_nnft-gauge-fields-os-rp-nogo-all-d-cumulants-wilson-and-spin2/NOTE.md)

## Headline Results
1. **OS Reflection-Positivity Failure Even at $N = \infty$ & Universal $L^1(\mathbb{R}^d)$ Källén–Lehmann No-Go:** Exact alternating-series interval proof certifies $C_F(17/(2\Lambda)) < 0$ strictly (violating gauge-invariant OS-RP at infinite width!), proves NO $L^1(\mathbb{R}^d)$ random-Fourier-feature NN-FT ($d \ge 2$) can satisfy Källén–Lehmann reflection positivity, and constructs the positive $L^1(\mathbb{R}^4)$ 3-term Pauli–Villars radial density compressing negative-norm ghosts exponentially.
2. **Exact All-$d \ge 3$ & All-$2m$ Cumulant Laws:** Proves $\gamma_2^{(d)}[F_{01}] = \frac{3(2d^3 - 2d^2 + 4d + 8)}{N(d-2)(d+2)^2}$ (recovering $5/N$ at $d=4$), proves unique global minimum $\frac{147}{32 N}$ at $d=6$ via the exact double-root identity $288d^3 - 243(d-2)(d+2)^2 = 9(d-6)^2(5d+6) \ge 0$, and derives exact 6th cumulant $\gamma_4^{(4)} = \frac{60}{N^2}$.
3. **Strict Wilson-Loop Monotonicity & Positive $O(1/N)$ Bias:** Proves $\langle W_q \rangle_1 > \langle W_q \rangle_2 > \cdots > \langle W_q \rangle_{\mathrm{Maxwell},\Lambda}$ for every $q \neq 0, L > 0$ via Hölder convexity of $e^{-x}I_0(x)$ and derives the exact positive bias $\frac{q^4}{64N}(\mathbb{E}[H^2] + 2\operatorname{Var}(H)) > 0$.
4. **Spin-2 Linearized Gravity NN-FT & Conformal-Factor No-Go:** Proves 4D Euclidean de Donder $P_{\mathrm{dD}}$ has indefinite signature `(9, 1)` (conformal eigenvalue `-1` forbidding real Gaussian output weights) and constructs the exact rank-5 PSD idempotent TT graviton projector $\Pi_{\mathrm{TT}}(w)$ annihilating all linearized diffeomorphisms $w\xi^\top + \xi w^\top$.

## Verification Artifacts
- **Python (pure stdlib, AST `0/0/0`, `python -W error`):** [`verify_nnft_gauge_fields.py`](../contributions/2026-12-01_nnft-gauge-fields-os-rp-nogo-all-d-cumulants-wilson-and-spin2/src/verify_nnft_gauge_fields.py) — `OVERALL: ALL PASS`, `SHA256-16: 0c7d070d62da6b11`.
- **Lean 4.36.0 (`-DwarningAsError=true`, `3.36s`, `0 sorry`, `0 warnings`, `0 Classical.choice`):** [`NNFTGaugeFields.lean`](../contributions/2026-12-01_nnft-gauge-fields-os-rp-nogo-all-d-cumulants-wilson-and-spin2/lean/NNFTGaugeFields.lean) — 4/4 headline theorems verified.
