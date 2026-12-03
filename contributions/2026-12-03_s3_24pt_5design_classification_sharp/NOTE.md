# Exact Spectral-Phase Energy Law, Doubling Dynamics, Pythagorean Non-Optimality Witness, and Sharpness Audit for 24-Point Spherical 5-Designs on $\mathbb{S}^3$ (`arXiv:2612.03094`)

- **Target paper:** Zhuo Cheng & Deyu Yu, *"Classification of 24-point spherical 5-designs on $\mathbb{S}^3$"*, `arXiv:2612.03094` (Nov 2026).
- **Exact Python verifier (zero floats):** [`verify_s3_24pt_5design_classification_sharp.py`](src/verify_s3_24pt_5design_classification_sharp.py) — `OVERALL: ALL PASS` under `python -W error`, SHA-256 `d6529d44ba7775cf73daf3e52560f95604e804062a5f16acba27599c297b32ce` (see [`s3_24pt_5design_classification_sharp_cert.json`](certificates/s3_24pt_5design_classification_sharp_cert.json)).
- **Lean 4.36.0 formalization (zero `Classical.choice`):** [`S3TwentyFourPt5DesignSharp.lean`](lean/S3TwentyFourPt5DesignSharp.lean) — 20/20 machine-checked theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary of Four Sharp Extensions & Complete Verification

Cheng & Yu resolve two longstanding conjectures of Cohn, Conway, Elkies, and Kumar (2007): (i) $N_5(\mathbb{S}^3) = 24$ and every 24-point spherical 5-design on $\mathbb{S}^3$ is orthogonally equivalent to a member $\mathcal{X}(1,\lambda_1,\lambda_2,\lambda_3)$ of the 3-parameter Hopf-fibre family of four regular hexagons over a regular tetrahedron, and (ii) no 24-point spherical code on $\mathbb{S}^3$ is universally optimal (`cor:no-universal`). Notably, Cheng & Yu's proof of `cor:no-universal` relies on two external citations from CCEK (2007): unique $D_4$ minimization of $E_{f_8}$ inside $\mathcal{X}$ (`[\S5]`) and the existence of a 24-point code beating $D_4$ (`[Prop. 3.1]`).

We deliver a **100% self-contained, zero-float algebraic verification** of the entire proof architecture and establish **four sharp extensions**:

### 1. Exact Spectral-Phase Energy Law ($5 \le k \le 11$), Exact Complementary-Phase Dictionary, and Toral Doubling Dynamics on $\mathcal{M}_{24}$
- **Exact Complementary-Phase Dictionary (Section 4.1):** For every $\mathcal{X}(\lambda_0,\lambda_1,\lambda_2,\lambda_3)$ with antipodal pair representatives $u_{j,m} = \lambda_j \omega^m a_j$ ($j \in \{0,1,2,3\}, m \in \{0,1,2\}$), the twelve unit complex numbers $z_i \in \mathbb{S}^1$ satisfying $(u_a \cdot u_b)^2 = |z_a - z_b|^2 / 12$ (`eq:phase-rel`) are given in exact closed form by
  $$z_{0, m} = +\lambda_0^2 \omega^{2m}, \qquad z_{j, m} = -\lambda_j^2 \omega^{2m} \quad (j \in \{1, 2, 3\}).$$
- **Exact Spectral-Phase Energy Law (Sharpening CCEK $\S5$ from $f_8$ to ALL $6 \le k \le 11$):** Let $p_3(X) := \sum_{i=1}^{12} z_i^3 = 3(\lambda_0^6 - \lambda_1^6 - \lambda_2^6 - \lambda_3^6)$ be the 3rd complementary-phase power sum. For every polynomial potential $f_k(t) = (1+t)^k$ with $5 \le k \le 11$, the entire 3-parameter energy landscape collapses to a single exact sum-of-squares formula:
  $$E_{f_k}\!\left(\mathcal{X}(1,\lambda_1,\lambda_2,\lambda_3)\right) = E_{f_k}(X_{24}) + C_k \cdot \left(16 - \frac{|p_3(X)|^2}{9}\right) = E_{f_k}(X_{24}) + C_k \sum_{0 \le j < \ell \le 3} |s_j - s_\ell|^2,$$
  where $s_0 = 1$, $s_j = -\lambda_j^6 \in \mathbb{S}^1$ ($j=1,2,3$), and the exact rational coefficients are:
  - $k = 5$: $E(D_4) = 1608$, $C_5 = 0$ (constant on $\mathcal{M}_{24}$);
  - $k = 6$: $E(D_4) = 2334$, $C_6 = \tfrac{1}{24}$, $\max \Delta E = \tfrac{2}{3}$;
  - $k = 7$: $E(D_4) = 3426$, $C_7 = \tfrac{7}{24}$, $\max \Delta E = \tfrac{14}{3}$;
  - $k = 8$: $E(D_4) = \tfrac{10131}{2}$, $C_8 = \tfrac{43}{36}$, $\max \Delta E = \tfrac{172}{9}$;
  - $k = 9$: $E(D_4) = \tfrac{15051}{2}$, $C_9 = \tfrac{15}{4}$, $\max \Delta E = 60$;
  - $k = 10$: $E(D_4) = \tfrac{89727}{8}$, $C_{10} = \tfrac{3845}{384}$, $\max \Delta E = \tfrac{3845}{24}$;
  - $k = 11$: $E(D_4) = \tfrac{134013}{8}$, $C_{11} = \tfrac{3069}{128}$, $\max \Delta E = \tfrac{3069}{8}$.
  Because $C_k > 0$ for all $6 \le k \le 11$, the sum-of-squares identity proves in **one line** (zero calculus!) that $E_{f_k}$ is uniquely minimized on $\mathcal{M}_{24}$ at $s_0 = s_1 = s_2 = s_3 = 1$, i.e. $\lambda_1^6 = \lambda_2^6 = \lambda_3^6 = -1$ (the $D_4$ 24-cell, $|p_3|^2 = 144$), eliminating CCEK $\S5$ as an external dependency!
- **Exact Doubling Dynamics (`lem:doubling`) & Max-to-Min Witness:** On normalized $\mu_3$-invariant coordinates $w_j = -\lambda_j^6/\lambda_0^6 \in \mathbb{S}^1$, Cheng–Yu's doubling map $z_i \mapsto z_i^2$ acts as the expanding toral endomorphism $(w_1, w_2, w_3) \mapsto (w_1^2, w_2^2, w_3^2)$. Thus $D_4 = (1,1,1)$ is fixed, while $X_{\mathrm{flip}} = \mathcal{X}(1, e^{i\pi/6}, 1, 1)$ has $(w_1,w_2,w_3) = (1, -1, -1)$, $p_3 = 0$ (**exact global maximizer** of $E_{f_k}$ on $\mathcal{M}_{24}$!), and maps in **one doubling step** straight to $D_4$ (**global minimizer**!).

### 2. Self-Contained Exact Pythagorean-Triple Witness $Z(325/397, 228/397) \subset \mathbb{S}^3$ Beating $D_4$
- Consider the 1-parameter $S_3 \times S_3 \times \mathbb{Z}_2$-symmetric non-antipodal 24-point code
  $$Z(r, s) = (T \times \{0\}) \cup (\{0\} \times T) \cup (-rT \times sT) \cup (sT \times -rT) \subset \mathbb{S}^3, \qquad r^2 + s^2 = 1,$$
  where $T = \{1, \omega, \omega^2\} \subset \mathbb{S}^1$. For any rational Pythagorean triple $(a, b, c)$ with $a^2 + b^2 = c^2$ and $(r, s) = (a/c, b/c)$, the $24 \times 24$ Gram matrix $G_Z = C G_4 C^\top$ has **pure rational entries in $\mathbb{Q}$**, exact rank $4$, strictly positive leading principal minors $(2, 3, 6, 9)$ of $2 G_4$, unit diagonal, and an exact 11-value distance spectrum across all 276 pairs.
- Searching all primitive Pythagorean triples with $c \le 500$, the **unique smallest witness** is $(a, b, c) = (325, 228, 397)$ (generated by $(m, n) = (19, 6)$), satisfying the exact rational inequality:
  $$E_{f_8}\!\left(Z\!\left(\tfrac{325}{397}, \tfrac{228}{397}\right)\right) - \frac{10131}{2} = -\frac{824146381253533004143516713061192169831823}{1523028743015611205103255191116947579367684} \approx -0.5411233 < 0,$$
  and strictly beating $D_4$ on $f_9$ and $f_{10}$ as well. Combined with Pillar 1, this provides a **100% self-contained, zero-float, zero-external-citation proof of Corollary 1.4** (`cor:no-universal`) directly in the Lean 4.36.0 kernel!

### 3. Sharpness of Theorem 1.2, Odd-Cardinality Nonexistence & Universal Borderline Partial-Pairing Elimination
- **Sharpness of $(s+1)e < D$:** At $d = 2$, $D = s + 1$ and $e = 1$ achieve exact boundary equality $(s+1)e = D$, where the regular $(2s+3)$-gon on $\mathbb{S}^1$ is a non-antipodal spherical $(2s+1)$-design for every $s \ge 1$.
- **Unconditional Odd-Cardinality Nonexistence Corollary:** Whenever $e$ is odd, $e \le s + 1$, and $(s+1)e < D = \binom{d+s-1}{s}$, antipodality contradicts odd $N = 2D + e$, so no spherical $(2s+1)$-design of size $2D+e$ exists.
- **Universal Borderline Partial-Pairing Elimination Theorem ($e = s+2$):** Whenever $D > (s+1)(s+2)$ (in particular for ALL $d \ge 5, s = 2$ and ALL $d \ge 5, s = 3$), EVERY partially-paired integer triple $(m, a, c)$ is eliminated directly from `eq:rank-trace`–`eq:CB-tail`, forcing $(m, a, c) = (2D + s + 2, D, s + 2)$ (completely antipode-free).
- Exhaustively certified `eq:threecases` $= \{(12,5,2),(14,6,2),(24,10,4)\}$, $M=10$ ($\sqrt{6} \notin \mathbb{Q}$), $M=11$ (11-sign parity), Bessel 3-sign parity, and the forced level-set split $|T_1|=|T_2|=12$.

### 4. Exact Symbolic Audit of Proposition 4.3, Lemma 4.2, $D_4$ Moments & $18\times 18$ Fourier Bases
- Symbolically verified in $\mathbb{Q}[a,b,c,d,e,f]$ (both Python and Lean 4 kernel) the exact truncated power-series log coefficients $[t^8]\log F = -ab$, $[t^{16}]\log F|_{a=e=0} = b^2 c$, and $[t^{32}]\log F|_{a=e=c=0} = b^4(f - bd)$.
- Certified Lemma 4.2 ($12^5 \not\equiv 0 \pmod p$ for all primes $p \ge 5$), all **126 monomials** of degree $\le 5$ on $X_{24}$ (`eq:D4-moments`), Proposition 4.4's exact triad identities, the regular-tetrahedron Hopf 2-design, and all **612 distinct ordered pairs** across $\mathcal{F}_1$ and $\mathcal{F}_2$ ($1 \le |k|+|l| \le 5$).

---

## Verification & Artifacts
- `python -W error contributions/2026-12-03_s3_24pt_5design_classification_sharp/src/verify_s3_24pt_5design_classification_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `d6529d44ba7775cf73daf3e52560f95604e804062a5f16acba27599c297b32ce`.
- `lean -DwarningAsError=true contributions/2026-12-03_s3_24pt_5design_classification_sharp/lean/S3TwentyFourPt5DesignSharp.lean` -> `LEAN_EXIT=0`, **20/20 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
