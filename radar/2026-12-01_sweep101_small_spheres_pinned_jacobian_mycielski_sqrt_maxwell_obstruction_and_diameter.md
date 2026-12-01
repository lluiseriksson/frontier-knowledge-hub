# Radar Sweep #101 — Exact Chromatic Numbers of Small Spheres: Closed-Form Pinned-Cycle Jacobian, Quadratic Mycielski Speedup, Universal $K_{n+1}$ Maxwell Obstruction, & Exact Spherical Diameter (`arXiv:2611.38307`)

- **Date:** 2026-12-01
- **Source:** Danila Cherkashin and Vsevolod Voronov, *"Exact chromatic numbers of small spheres"* (`arXiv:2611.38307`)
- **Contribution:** #114 (`contributions/2026-12-01_small-spheres-pinned-jacobian-mycielski-sqrt-maxwell-obstruction-and-diameter/`)
- **Opportunity ID:** `OPP-2026-12-01-123`
- **Target Public Repos:** `lluiseriksson/frontier-knowledge-hub`, `lluiseriksson/combinatorial-proofs`

## Key Verified Results
1. **Closed-Form Pinned-Cycle Gram/Jacobian Determinants (`Lemma lem:pinnedcycle`):** Proves $\det G(y_{s-1}, y_s, y_{s+1}) = 4(1-b)(1-a)^2(a+b)$, $c_s^2 = \frac{4(1-b)(1-a)(a+b)}{1+a} \le 1-a^2$ (unique maximizer $b^* = \frac{1-a}{2}$, so $m=3$ optimal for all $a > -1/2$), and full $m(n-1)\times m(n-1)$ Jacobian determinant $|\det DF(y)| = 2^m(1-a)^{m(n-1)/2}(1+a)^{m(n-3)/2}((1-b)(a+b))^{m/2}$.
2. **Quadratic Speedup of the Mycielski Shooting Recurrence (`Lemma lem:shoot`):** Proves $\theta_{j+1}-\theta_j \ge \arccos(-a/b) \ge \sqrt{\frac{2(b+a)}{b}}$ on $[0,\pi/2]$, slashing guaranteed Mycielski layers from $O(1/(b+a))$ to $O(1/\sqrt{b+a})$ ($15{,}701 \to 112$, **$>140\times$** at $b+a=10^{-4}$).
3. **Universal $K_{n+1}$ Maxwell Rigidity Obstruction (`Theorem thm:finite`):** Proves $|E(K_{n+1})| = (n-1)(n+1) - \binom{n}{2} + 1$ for all $n \ge 3$, so **$K_{n+1}$ is never a regular witness on $S^{n-1}$**; every $(n+1)$-critical regular witness is $K_{n+1}$-free with $|V(H)| \ge \lceil n(n-1)/(n-2) \rceil$ ($|V|\ge 6$ for $n=3,4$; $\ge n+2$ for $n\ge 5$).
4. **Strict Monotonicity & Sandwich of $r_\Delta(n)$ + Exact Closed-Form $\operatorname{diam}(G_a)$:** Proves $r_\Delta(n)$ is strictly decreasing ($\forall n \ge 2$) and $\frac{1}{2}+\frac{1}{4(n+2)} < r_\Delta(n) < \frac{1}{2}+\frac{1}{4n}$ ($\forall n \ge 3$); proves exact diameter $\operatorname{diam}(G_a) = \max(2,\lceil \pi/\arccos(a)\rceil)$ ($a\ge 0$) and $\max(3,\lceil(\pi/\arccos(-a)+1)/2\rceil)$ ($a<0$, exact factor-of-2 antipodal halving).

## Verification Artifacts
- Exact Python verifier: `OVERALL: ALL PASS`, SHA-256 `a8ba723bad6f0269294cdf6a2d3255e81dd65d28b4c9e91cb82e7087f7868497`
- Lean 4.36.0 (`SmallSpheresSharp.lean`): `9/9` theorems, `EXIT 0` (`2.36s`), `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**
