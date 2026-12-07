# arXiv:2612.06576 (`math.NT`, `math.CA`) — On Metric Properties of Heisenberg Continued Fractions in $\mathbb{R}^3$

- **Title:** On metric properties of Heisenberg continued fractions in $\mathbb{R}^3$
- **Authors:** Alexander Burch, Kyle Hambrook
- **arXiv ID:** `2612.06576`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Heisenberg Siegel–Geometric Coordinate Equivalence (`confrac`):** For Siegel-model integer points $(a+bi, c+di) \in \mathcal{S}(\mathbb{Z})$ satisfying $(a^2+b^2)/2 = c$, parity forces $1+i \mid a+bi$, giving $\mathcal{H}(\mathbb{Z}) = \mathcal{S}(\mathbb{Z})$ and rational equivalence $\mathcal{H}(\mathbb{Q}) = \mathcal{S}(\mathbb{Q})$.
2. **Three-Row Convergent Recurrence & Growth (`recurrencerelation`, `denomincreasing`):** Initialized from $(q_{-2},r_{-2},p_{-2})=(1,0,0)$ and $(q_{-1},r_{-1},p_{-1})=(0,0,-1)$, matrix $Q_n$ generates $[0;\gamma_1,\dots,\gamma_n] = (r_n/q_n, p_n/q_n)$ with unconditional exponential denominator growth $|q_n| \ge 2^{n/2}$ (strictly increasing when $\|\gamma_i\| \ge 2$).
3. **Asymptotic Cylinder & Digit Scaling (`denomgrowth`, `denombounds`):** Forward iterates $h_n = T^n(h) = (u_n,v_n)$ satisfy $|q_{n-1}| \asymp |v_{n-1} q_n|$ with constant $\mathcal{R}^2$ where $\mathcal{R} = \prod_{n=1}^\infty (1+2^{-n/4})^2$, and digits $\gamma_{n+1}=(\alpha_{n+1},\beta_{n+1})$ satisfy $|q_{n+1}| \asymp |\beta_{n+1} q_n|$ with explicit factor $16\mathcal{R}^2$.

## Verification Artifacts
- Exact Python verifier: `verify_heisenberg_continued_fractions_metric.py` (pure stdlib Gaussian-integer $\mathbb{Z}[i]$ exact arithmetic checking $(a^2+b^2)/2 \in \mathbb{Z} \iff (1+i) \mid (a+bi)$, iterating the $3\times 3$ matrix recurrence $Q_n$ on concrete $\mathcal{S}(\mathbb{Z})$ digits and verifying $|q_n|^2 \ge 2^n$, and checking exact Korányi–Cygan distance numerator algebra).
- Formal Lean 4.36.0 module: `lean/HeisenbergContinuedFractionsMetric.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
