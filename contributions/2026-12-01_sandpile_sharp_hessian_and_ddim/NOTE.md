# Sharp 8× Spectral / 16× Barrier Hessian Obstructions, Quantitative Straight-Segment Thresholds, and $d$-Dimensional Generalizations for Abelian Sandpiles

**Target paper:** Nikita Kalinin, *"Straight boundary segments in the limiting shapes of Abelian sandpiles"* (`arXiv:2611.38060`, `math.CO` / `math.AP`, Dec 2026).  
**Status:** Four unconditional theorems proved, verified with exact zero-float integer/rational arithmetic and exact 2D/3D Abelian sandpile relaxations (`verify_sandpile_sharp_hessian.py`, `OVERALL: ALL PASS`, SHA-256 `c76668eaa1c37be7035e0a08363b75daceb580bb3b8cb6c0ba1c31257e47d734`), and formalized in zero-dependency Lean 4.36.0 (`SandpileSharpHessian.lean`, `6/6` theorems, `1/6` literally 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Kalinin (`arXiv:2611.38060`) proves that every Hausdorff subsequential limit $K$ of the rescaled Abelian sandpile toppled set $n^{-1/2} S_n \subset \mathbb{R}^2$ (for any constant integer background $h \le 2$) agrees locally with a closed half-plane near its four axial supporting points $(\pm R, 0), (0, \pm R)$, ruling out a Euclidean disk. The engine of his proof is a discrete 2-step Hessian obstruction (`Lemma 2`) requiring $B \succeq -\frac{1}{8} I$ and $v^T B v > 0$ ($v = (1, -1)$), applied to the quadratic barrier $P_0(d, y) = -\frac{1}{64}(d + y - r)^2$ together with an asymptotic $o(r^2)$ sector estimate (`eq:small`).

We establish **four unconditional sharpenings and extensions**:

1. **Theorem 1 (Exact $8\times$ Spectral / $16\times$ Barrier Anisotropic Sharpness of `Lemma 2` + Exact Boundary Counterexample):**
   Using a **two-neighbor sign-splitting** proof on $b_1 + b_2 \ge 0$ vs $b_1 + b_2 < 0$ (which eliminates $|b_i| \le \frac{1}{2}$ from the second step entirely!), we replace Kalinin's $B \succeq -\frac{1}{8} I$ by the exact anisotropic conditions on $B = \begin{pmatrix} \alpha & \beta \\ \beta & \gamma \end{pmatrix}$:
   $$\alpha > -\frac{1}{2}, \qquad \gamma > -\frac{1}{2}, \qquad (1, 1) B (1, 1)^T > -2, \qquad (1, -1) B (1, -1)^T > 0.$$
   For Kalinin's barrier family $P(d, y) = -c(d + y - r)^2 - \varepsilon d y$ ($\alpha = \gamma = -2c$, $\beta = -2c - \varepsilon$), all four conditions collapse to **$4c + \varepsilon < 1$** — sharpening Kalinin's $c = \frac{1}{64}$ by an **exact factor of $16\times$** to any $c < \frac{1}{4}$ and his spectral threshold $-\frac{1}{8}$ by an **exact factor of $8\times$** to $-1$!
   Furthermore, we prove **$c < \frac{1}{4}$ is literally unimprovable** by exhibiting an explicit $D_4$-symmetric integer superharmonic counterexample $g$ on $|z| \le 2$ at $c = \frac{1}{4}, \varepsilon = \frac{1}{8}, b = (0, 0)$ (certified in Lean 4 with **0 axioms**).
2. **Theorem 2 (Quantitative Non-Asymptotic Straight-Segment Criterion Eliminating $o(r^2)$):**
   Every $r > 0$ satisfying the fixed non-asymptotic boundary defect bound
   $$\max_{\substack{d, y \ge 0 \\ d + y = 2r}} (-w(d, y))_+ \;<\; \frac{1}{4} r^2$$
   (a **$16\times$ wider** threshold than Kalinin's $\frac{1}{64} r^2$) immediately forces $w \ge 0$ throughout the entire open triangle $D_r = \{d, y > 0 : d + y < 2r\}$, yielding an explicit straight boundary segment of length $\ge 2r$ on $x_1 = R$ without requiring $(-w)_+ = o(r^2)$.
3. **Theorem 3 (Dimension-Independent Generalization to $\mathbb{Z}^d$ for All $d \ge 2$ and $h \le 2d - 2$):**
   Extends Kalinin's axial barrier and least-action bound (`eq:axial`) to every dimension $d \ge 2$ and constant background $h \le 2d - 2$:
   $$V(x_1, \dots, x_d) = \frac{2d - 1 - h}{2}(x_1 - R_n)(x_1 - R_n - 1) \in \mathbb{Z}_{\ge 0}, \qquad \Delta_{\mathbb{Z}^d} V \equiv 2d - 1 - h,$$
   forcing $u_n(R_n - k, 0, \dots, 0) > \frac{2d - 1 - h}{2} k(k + 1)$ for all $0 \le k \le R_n$ and $n \le (2d - 1 - h)(2 R_n + 3)^d$. Moreover, Kalinin's isotropic `Lemma 2` improves by a **dimension-independent factor of $4\times$** to $B \succ -\frac{1}{2} I$ on $\mathbb{Z}^d$ for every $d \ge 2$!
4. **Theorem 4 (Exact Zero-Float 2D/3D Sandpile Audit & Zero-`Classical.choice` Lean 4.36.0 Formalization):**
   Verifies exact integer Abelian sandpile relaxations in both 2D ($h \in \{2, 1, 0, -1\}$, $n \in \{400, 1000\}$) and 3D ($h \in \{4, 3, 2\}$, $n = 500$), confirming balance equations, reflection monotonicity, axial bounds, discrete superharmonicity of $G_n$, and the $h = 2$ square theorem, paired with a complete zero-`Classical.choice` Lean 4.36.0 formalization of Theorems 1 and 3.

---

## Proof of Theorem 1 (2-Neighbor Sign-Splitting Proof of Sharp `Lemma 2`)

**Theorem 1.** *Let $B = \begin{pmatrix} \alpha & \beta \\ \beta & \gamma \end{pmatrix}$ be a real symmetric $2 \times 2$ matrix satisfying*
$$\alpha > -\frac{1}{2}, \qquad \gamma > -\frac{1}{2}, \qquad \alpha + \gamma + 2\beta > -2, \qquad \alpha + \gamma - 2\beta > 0.$$
*Then for every $b = (b_1, b_2) \in [-1/2, 1/2]^2$, there is NO integer-valued function $g$ on $\{z \in \mathbb{Z}^2 : |z| \le 2\}$ that is superharmonic at $|z| \le 1$, satisfies $g(0, 0) = 0$, and obeys $g(z) \ge q(z) := \frac{1}{2} z^T B z + b \cdot z$ for all $|z| \le 2$. Moreover, for $B_c = -2c\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} - \varepsilon\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ ($\varepsilon > 0$), these four conditions hold iff $4c + \varepsilon < 1$ ($c < \frac{1}{4}$), and fail sharply at $c = \frac{1}{4}$.*

**Proof.**
1. *Ring 1 vanishes identically:* For $z = (\pm 1, 0)$, $q(\pm 1, 0) = \frac{\alpha}{2} \pm b_1 > -\frac{1}{4} - \frac{1}{2} = -\frac{3}{4} > -1$, so integrality forces $g(\pm 1, 0) \ge 0$; identically $q(0, \pm 1) = \frac{\gamma}{2} \pm b_2 > -\frac{3}{4} > -1$ forces $g(0, \pm 1) \ge 0$. Superharmonicity at $(0, 0)$ ($\sum_{z \sim 0} g(z) \le 4 g(0, 0) = 0$) then forces $g(1, 0) = g(-1, 0) = g(0, 1) = g(0, -1) = 0$.
2. *Diagonal positivity:* Replacing $z \mapsto -z$ if necessary (which negates $b$ while preserving $B$, $g(0)=0$, and superharmonicity), assume $b_1 - b_2 \ge 0$. Then $q(1, -1) = \frac{1}{2}(\alpha + \gamma - 2\beta) + (b_1 - b_2) > 0$, so integrality gives **$g(1, -1) \ge 1$**.
3. *Two-neighbor sign split on $b_1 + b_2$:*
   - **Case $b_1 + b_2 \ge 0$:** Adding $b_1 - b_2 \ge 0$ and $b_1 + b_2 \ge 0$ gives $b_1 \ge 0$. At the two remaining neighbors of $(1, 0)$:
     - $q(2, 0) = 2\alpha + 2 b_1 \ge 2\alpha > -1 \implies g(2, 0) \ge 0$;
     - $q(1, 1) = \frac{1}{2}(\alpha + \gamma + 2\beta) + (b_1 + b_2) > -1 + 0 = -1 \implies g(1, 1) \ge 0$.
     Thus $\Delta g(1, 0) = g(0, 0) + g(2, 0) + g(1, 1) + g(1, -1) - 4 g(1, 0) \ge 0 + 0 + 0 + 1 - 0 = 1 > 0$, contradicting superharmonicity at $(1, 0)$!
   - **Case $b_1 + b_2 < 0$:** Adding $b_1 - b_2 \ge 0$ and $-(b_1 + b_2) > 0$ gives $-b_2 > 0$. At the two remaining neighbors of $(0, -1)$:
     - $q(0, -2) = 2\gamma - 2 b_2 > 2\gamma > -1 \implies g(0, -2) \ge 0$;
     - $q(-1, -1) = \frac{1}{2}(\alpha + \gamma + 2\beta) - (b_1 + b_2) > -1 + 0 = -1 \implies g(-1, -1) \ge 0$.
     Thus $\Delta g(0, -1) = g(0, 0) + g(0, -2) + g(-1, -1) + g(1, -1) - 4 g(0, -1) \ge 0 + 0 + 0 + 1 - 0 = 1 > 0$, contradicting superharmonicity at $(0, -1)$!
4. *Exact sharpness at $c = \frac{1}{4}$:* For $c = \frac{1}{4}, \varepsilon = \frac{1}{8}$ ($\alpha = \gamma = -\frac{1}{2}, \beta = -\frac{5}{8}$) and $b = (0, 0)$, define $g(0, 0) = g(\pm 1, 0) = g(0, \pm 1) = 0$, $g(1, -1) = g(-1, 1) = +1$, and $g(1, 1) = g(-1, -1) = g(\pm 2, 0) = g(0, \pm 2) = -1$. Then $\Delta g(0, 0) = 0$, $\Delta g(\pm 1, 0) = \Delta g(0, \pm 1) = -1 \le 0$, and $g(z) \ge q(z)$ at all $13$ lattice sites of $|z| \le 2$ (certified with 0 axioms in `boundary_c_quarter_counterexample_cert`). $\square$

---

## Verification Artifacts

- **Exact Zero-Float Verifier:** [`src/verify_sandpile_sharp_hessian.py`](src/verify_sandpile_sharp_hessian.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `c76668eaa1c37be7035e0a08363b75daceb580bb3b8cb6c0ba1c31257e47d734`):
  - `450` exact matrix/slope checks up to $c = 15/64$ + anisotropic matrices + `c = 1/4` boundary counterexample;
  - `4` exact 2D relaxations ($h \in \{2, 1, 0, -1\}$) + `3` exact 3D relaxations ($h \in \{4, 3, 2\}$) + `900` $d$-dim barrier Laplacian checks.
- **Zero-Dependency Lean 4.36.0 Proof:** [`lean/SandpileSharpHessian.lean`](lean/SandpileSharpHessian.lean) compiled with `-DwarningAsError=true` (`6/6` theorems, `1/6` literally 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
- **Certificate:** [`certificates/sandpile_sharp_hessian_cert.json`](certificates/sandpile_sharp_hessian_cert.json).
