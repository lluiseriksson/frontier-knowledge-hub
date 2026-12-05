# arXiv:2611.41274 — The Reverse Mathematics of Mixed Nash Equilibria in Continuous Games

- **Authors**: Weiguang Peng (Southwest University, Chongqing), NingNing Peng (Wuhan University of Technology)
- **arXiv ID**: `2611.41274` (math.LO; MSC 2020: `03B30, 03F35, 91A10, 91A06`)
- **Contribution Directory**: `contributions/2026-12-05_mixed_nash_continuous_games/`
- **Lean Theorems Added**: `20` (cumulative MSI hub total: `8,780`, zero `sorry`, zero warnings, zero `Classical.choice`/`Quot.sound`)

## Core Results Verified
1. **Reverse Mathematics Classification (`thm:main`, `cor:sequential`)**: Over $\mathsf{RCA}_0$, $\mathsf{WKL}_0$ is equivalent to mixed Nash equilibrium existence ($\mathsf{CNE}$) for jointly compact continuous games, its sequential version ($\mathsf{SeqCNE}$), and already for **1-player** games on Cantor space $2^{\mathbb N}$ with a $1$-Lipschitz payoff taking values in $[-1,0]$.
2. **Smooth Analytic Zero-Sum Reversal (`thm:skewequilibrium`)**: Over $\mathsf{RCA}_0$, $\mathsf{WKL}_0$ is already equivalent to symmetric mixed Nash equilibrium existence $(\mu,\mu)$ for symmetric two-player zero-sum games on $[0,1]^2$ whose skew-symmetric row payoff belongs to the entire-function class $\mathcal A^{\mathbb Q}$ (exact rational Taylor coefficients with common bounds $\|A\|_2 \le 2^{-10}$ and $\|A\|_R \le 2^{R^2+3}$).
3. **Orthogonal Polynomial & Signed Tree-Flow Construction (`lem:skewbasis`, `lem:flowpath`, `lem:skewdiagonal`)**: Using rational orthogonal polynomials $V_n \in \operatorname{span}_{\mathbb Q}\{x^{n+1},\dots,x^{2n+2}\}$ with $|V_n|_c=1$ and $\operatorname{Leb}(V_n)=\operatorname{Leb}(V_n V_k)=0$ ($k<n$), every Taylor monomial $x^a y^b$ in $A_T(x,y)$ only receives terms with $2j+2 \le \max\{a,b\}$. Positive rational polynomial densities $h_s \in [3/4,5/4]$ along depth-$(s+1)$ nodes force any equilibrium section $u(x)=A_T(x,\mu)=0$, which extracts a (possibly signed) tree flow $a_n = \mu(E_n)/\vartheta_n$ satisfying $a_0=1$, $a_n = a_{2n+1}+a_{2n+2}$, and $a_n=0$ off $T$.
4. **Constructive Approximation & $\omega$-Model Separation (`cor:separation`, `lem:rational-approximate-equilibria`, `cor:base-system-approximation`)**: Over $\mathsf{RCA}_0$, rational finite-support $\varepsilon$-Nash equilibria always exist for finite-player continuous games (via Harrington's $\Pi^1_1$-conservation) and for countable games under a common continuity modulus or Lipschitz bound; a Scott ideal of low sets separates $\mathsf{CNE}$ (even under separately asserted compactness) from $\mathsf{ACA}_0$.

## Independent Computational & Formal Audit
- **Zero-Float Exact Rational Sieve (`verify_mixed_nash_continuous_games.py`)**:
  - Constructs the exact rational orthogonal polynomial family $V_0,\dots,V_7$ ($|V_n|_c=1$, vanishing order $\ge n+1$, exact $\operatorname{Leb}(V_n)=0$ and pairwise orthogonality $\operatorname{Leb}(V_n V_k)=0$).
  - Verifies exact Taylor-coefficient finiteness cutoff $2j+2 \le \max\{a,b\}$, skew-symmetry $c_{ab}=-c_{ba}$, radius bounds $\|H-H_{<s}\|_R \le 2^{R^2-s+2}$ and $\|A_T\|_2 \le 2^{-14}$, and density bounds $3/4 \le h_s \le 5/4$ with exact $\rho_s(f_j)=0$ ($j<s$) and $\operatorname{Leb}(O_j(x) A_T(x,\mu)) = -w_j \zeta_{2j+1}\mu(f_j)$.
  - Executes the signed tree-flow path extractor (`lem:flowpath`) on signed non-monotone flows, verifies Cantor $1$-Lipschitz payoff `u_T` bounds, and solves rational $\varepsilon$-Nash profiles on finite discretized games.
- **Constructive Lean 4.36.0 (`MixedNashContinuousGames.lean`)**:
  - 20 constructive theorems covering binary-tree indexing, vanishing-order cutoffs, skew-symmetry zero-value identities, scaled integer signed-flow extraction (`eta -> eta/4`), entire-series exponent dominance `R^2 + (d+4)^2 >= 2*R*d`, Cantor dyadic tail bounds, and regret-splitting denominators.
