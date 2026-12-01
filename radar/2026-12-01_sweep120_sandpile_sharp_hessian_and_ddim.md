# Radar Sweep #120 — Straight Boundary Segments of Abelian Sandpiles (`arXiv:2611.38060`)

- **Date:** 2026-12-01
- **Source:** Nikita Kalinin, *"Straight boundary segments in the limiting shapes of Abelian sandpiles"* (`arXiv:2611.38060`, `math.CO` / `math.AP`)
- **Opportunity ID:** `OPP-2026-12-01-142`
- **Contribution #133:** [`contributions/2026-12-01_sandpile_sharp_hessian_and_ddim/NOTE.md`](../contributions/2026-12-01_sandpile_sharp_hessian_and_ddim/NOTE.md)
- **Target Repos:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/combinatorics-formal`

## Summary of Unconditional Contributions
1. **Exact 8× Spectral / 16× Barrier Anisotropic Sharpness of `Lemma 2` + Boundary Counterexample:** Replaces Kalinin's isotropic $B \succeq -\frac{1}{8}I$ via a 2-neighbor sign-splitting proof on $b_1 + b_2 \ge 0$ vs $< 0$, proving impossibility under $\alpha > -1/2, \gamma > -1/2, (1,1)B(1,1)^T > -2, (1,-1)B(1,-1)^T > 0$ (formalized unconditionally in Lean 4 with `0 Classical.choice`). Improves Kalinin's barrier $P_0(d,y) = -c(d+y-r)^2$ by **$16\times$** from $c = 1/64$ to any $c < 1/4$ (spectral threshold $-1$ vs $-1/8$, **$8\times$** improvement), and proves exact unimprovability at $c = 1/4$ via an explicit $D_4$-symmetric integer superharmonic witness on $|z| \le 2$ (0-axiom Lean 4 cert).
2. **Quantitative Non-Asymptotic Straight-Segment Criterion:** Eliminates $(-w)_+ = o(r^2)$ — any $r > 0$ with $\max_{d+y=2r}(-w)_+ < \frac{1}{4}r^2$ ($16\times$ wider than $\frac{1}{64}r^2$) already forces $w \ge 0$ on the entire triangle $D_r$ and a straight boundary segment of length $\ge 2r$.
3. **$d$-Dimensional Generalization ($\mathbb{Z}^d$, $d \ge 2$, $h \le 2d - 2$):** Extends Kalinin's axial barrier to $V(x) = \frac{2d-1-h}{2}(x_1-R_n)(x_1-R_n-1)$ ($\Delta_{\mathbb{Z}^d} V \equiv 2d-1-h$) and improves isotropic `Lemma 2` by a dimension-independent **$4\times$** to $B \succ -\frac{1}{2}I$ in every dimension $d \ge 2$.
4. **Exact Zero-Float 2D & 3D Sandpile Relaxations:** Verifies exact integer Abelian sandpile relaxations in 2D ($h \in \{2,1,0,-1\}$) and 3D ($h \in \{4,3,2\}$), confirming balance equations, reflection monotonicity, axial bounds, $G_n$ superharmonicity, and the $h=2$ square theorem.

## Verification
- **Python (zero-float):** `python -W error contributions/2026-12-01_sandpile_sharp_hessian_and_ddim/src/verify_sandpile_sharp_hessian.py` -> `OVERALL: ALL PASS`, SHA-256 `c76668eaa1c37be7035e0a08363b75daceb580bb3b8cb6c0ba1c31257e47d734`.
- **Lean 4.36.0 (`-DwarningAsError=true`):** `contributions/2026-12-01_sandpile_sharp_hessian_and_ddim/lean/SandpileSharpHessian.lean` -> `EXIT 0`, `6/6` theorems (`1/6` literally 0-axiom), `0 sorry`, `0 warnings`, `0 Classical.choice` (`2.23s`).
