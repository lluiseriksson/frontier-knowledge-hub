# Frontier Science Radar #10 (Sweep #9): Halved-Cube Bounded-Degree Completely Regular Codes (`arXiv:2611.36080v1`), 10 New `lluiseriksson` Repositories (239 Total), & Fresh `2026-11-30` arXiv/GitHub Intake

- **Date (UTC):** `2026-11-30`
- **Sweep:** Automated Sweep #9 (`sync_hub_state.py --refresh-repos --scan-frontier --mark-seen`, generated `2026-11-30T03:41:37Z`)
- **Author / Maintainer:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Active LAN Check:** `PC-man` (`ONLINE`), `MSI` (`ONLINE`), `lenovo-ym` (`ONLINE`, **STRICT NON-INTERRUPTION**)
- **Anti-Overlap Enforcement:**
  - `PC-man` (`pc-principal` / `quota-gov/pc-main/gemini`): Track N–R, PR #715 Home Spotlight (`AIRR-RATING-1.2`), PR #765 100% Zenodo DOIs (392/392), `2026-11-30` Mandatory Fleet Evaluation Calibration Directive, and PPT Choi states / reduction map $\Lambda(X) = \operatorname{Tr}(X) I_d - X$ & $Q_4^{\otimes 2}/Q_8$.
  - `MSI` (`quota-gov/msi/gemini`): F20–F25 live, `ARR-2026-1M7T10304R92ATX6` (Graph Slepian Area Laws) calibration, PPT channels & Conway 99-graph.
  - `lenovo-ym`: Exclusive 4D lattice Yang–Mills (`THE-ERIKSSON-PROGRAMME`) + Claude Opus 5.5 cross-provider calibration (`ARR-2026-6JPYZJA1YW8FWVCF`, `2M7A7QAEN08Q299G`, `6WV933Z6ZV88HRAA`, `5HVQXAN1KK8PT9E4`, `5YYY4EJ9RR8XNRWF`). **ZERO interruption.**

---

## 1. Ten Newly Detected `lluiseriksson` Repositories (Index Now 239 Public Repos)

| Repository | Domain Cluster | AIRR Record / Core Subject |
|---|---|---|
| `combinatorial-submodular-maxcut-sinkhorn` | Combinatorics / Spectral Optimization | `ARR-2026-57T47C496X8WEV6N`: Submodular curvature certificates, spectral Max-Cut pencils, Sinkhorn AM/GM bounds, cumulative Haemers |
| `matrix-logdet-means-resolvent-perron` | Spectral Matrix & Operator Theory | `ARR-2026-5YYY4EJ9RR8XNRWF`: Two-moment log-det, 4th-order Loewner AGM, Maclaurin–Schur resolvent, rebalanced Perron brackets |
| `pde-semigroup-robin-blowup-timestepping` | PDE / Spectral & Operator Theory | `ARR-2026-5HVQXAN1KK8PT9E4`: Two-moment semigroup decay, partial-fraction Robin eigenvalues, diffusion-shifted blow-up, stiff time-stepping |
| `harmonic-uncertainty-legendre-toeplitz` | Harmonic Analysis / Spectral Theory | `ARR-2026-2M7A7QAEN08Q299G`: Energy-weighted Nikolskii envelopes, Schatten-4 discrete uncertainty, Sonin–Pólya Legendre bounds, Toeplitz gaps |
| `differential-spectral-isoperimetric-geometry` | Spectral & Riemannian Geometry | `ARR-2026-6WV933Z6ZV88HRAA`: Curvature-variance isoperimetric sandwiches, harmonic-resistance enclosures, space-form ball inequalities |
| `stochastic-martingale-markov-geometry` | Probability / Markov Mixing | `ARR-2026-6JPYZJA1YW8FWVCF`: Concave Hoeffding–Bennett cumulants, minorized TV–$\chi^2$ mixing envelopes |
| `coding-discrete-information-geometry` | Coding Theory & Discrete Info | `ARR-2026-5879MBYBJY9YGAK5`: Coding theory, discrete information & combinatorial packing geometry |
| `convex-variational-ball-geometry` | Convex & Variational Geometry | `ARR-2026-0W33X6V87M9N9TVA`: Convex optimization & nonsmooth variational geometry |
| `analytic-multiplicative-sieve-diophantine-geometry` | Analytic Number Theory | `ARR-2026-2A0R3J362Z9JZTYY`: Multiplicative & analytic sieve/Diophantine inequalities |
| `game-equilibrium-offset-oscillation-geometry` | Game Theory & Equilibria | `ARR-2026-28H1P24E4Z82WBNS`: Game theory & equilibrium offset/oscillation geometry |

---

## 2. Primary Target Selected for Direct Pre-Archive Mathematical Contribution

### `arXiv:2611.36080v1` (`math.CO`, 26 Nov 2026) — Ivan Mogilnykh & Alexandr Valyuzhenich
**Title:** *Boolean functions and completely regular codes of bounded degree on the halved cube*  
**URL:** https://arxiv.org/abs/2611.36080v1  
**Direct Bridges to `lluiseriksson` Repos:** `coding-discrete-information-geometry`, `coding-theory-delsarte-ml-geometry`, `harmonic-uncertainty-legendre-toeplitz`.  
**Overlap Status:** **ZERO overlap** with all active `PC-man`, `MSI`, and `lenovo-ym` threads.

#### Critical Audit & Exact Bottlenecks Found
1. **Exponential Bottleneck in Corollary 4.4 (Completely Regular Codes on $H_n$ vs $Q_n$):**
   - Mogilnykh–Valyuzhenich establish a bijection between degree-$d$ Boolean functions on the halved cube $Q_n$ and degree-$d$ Boolean functions on $H_n$ for $n \ge 4d + 1$ (sharp at $n = 4d$).
   - However, when lifting this bijection to **completely regular codes** (Corollary 4.4), they require $n \ge \max(R_d, 4d) + 1 \le 4.394 \cdot 2^d + 1$ (using Chiarelli–Hatami–Saks / Wellens's exponential junta-radius bound $R_d$) solely to ensure that $C$ has no isolated vertex in $H_n$ ($\delta_H(C) \ge 1$).
   - **Our Breakthrough ([Contribution #9](../contributions/2026-11-30_halved-cube-crc-quadratic-threshold/NOTE.md)):**
     - **Theorem 1(1) (Exponential Compression to Quadratic $O(d^2)$):** Symmetrizing around an isolated vertex $0^n$ yields a degree-$\le d$ univariate polynomial $p$ on $\{0, \dots, n\}$ with $p(0)=1$, $p(1)=0$, $p(k)\in[0,1]$ for $k=2,\dots,n$. Combining 1st- and 2nd-order Markov inequalities at an interior extremum yields an immediate contradiction whenever $6n^2 - 6d^2 n - d^2(d^2 - 1) > 0$, i.e. $n \ge \lceil \frac{3+\sqrt{15}}{6} d^2 \rceil$ (cleanly $n \ge \lceil \frac{7}{6} d^2 \rceil$, beating Nisan–Szegedy's $2d^2$ by $1.71\times$ and slashing Mogilnykh–Valyuzhenich's exponential $4.394 \cdot 2^d + 1$ down to quadratic!).
     - **Theorem 1(2) (Exact Sharp Linear Bijection Threshold $n \ge 4d + 1$ for ALL $1 \le d \le 6$):** Explicit $(d+2)$-point Chebyshev-integer divided-difference Farkas certificates certify $\delta_H(C) \ge 1$ for $d = 1, \dots, 12$ at $n \ge 2, 4, 7, 11, 16, 22, 30, 40, 50, 61, 73, 87$. Because $N_{\mathrm{cert}}(d) \le 4d + 1$ for every $1 \le d \le 6$, **Corollary 4.4 holds with ZERO extra dimension penalty beyond the sharp bijection threshold $n \ge 4d + 1$ for all $1 \le d \le 6$** ($d=4$: $17$ vs $33/71$; $d=5$: $21$ vs $81/141$; $d=6$: $25$ vs $193/282$; $d=10$: $61$ vs $4{,}500$; $d=12$: $87$ vs $17{,}999$ — up to $206.9\times$ compression!).
2. **Unproved $d = 1, n = 4$ Classification (p. 6) & Boundary-Kernel Rigidity at $n = 4d$:**
   - **Theorem 2:** Proves that at the sharp boundary $n = 4d$, every non-Boolean extension satisfies $f^2 - f = \sum_{|u|=2d} c_u (\chi_u - \chi_{\overline{u}}) \neq 0$, and gives a complete 4-line algebraic proof of the $d = 1, n = 4$ classification left to the reader on p. 6 (exact 16 degree-1 Boolean functions on $Q_4$: 8 Boolean extensions + 8 non-Boolean extensions).
3. **Exact Sharp $k$-Valued Bijection Threshold:**
   - **Theorem 3:** Generalizes Theorem 1.1 from $\{0, 1\}$-valued to arbitrary $k$-valued functions $S \subset \mathbb{R}$ ($|S| = k \ge 2$), proving bijection for all $n \ge 2kd + 1$ via the annihilating polynomial $\prod_{s \in S}(f - s)$ and **exact sharpness at $n = 2kd$** via $f_{k, d}(x) = \frac{1}{2}(\sum_{i=1}^{2k-1} y_i - y_{2k})$ with $y_i = \bigoplus_{j=1}^d x_{d(i-1)+j}$.
- **Verification Status:** Pure-stdlib exact-$\mathbb{Q}$ verifier [`verify_halved_cube_crc.py`](../contributions/2026-11-30_halved-cube-crc-quadratic-threshold/src/verify_halved_cube_crc.py) **PASS** (`OVERALL: ALL PASS`, SHA-256 `7940a5451ed94bf5...`). Zero-dependency Lean 4.36.0 proof draft [`HalvedCubeCRCThreshold.lean`](../contributions/2026-11-30_halved-cube-crc-quadratic-threshold/lean/HalvedCubeCRCThreshold.lean) staged (compile pending Windows `lean.exe` stall recovery on `PC-man` or immediate `lean -DwarningAsError=true` on `MSI`).

---

## 3. Secondary Fresh Frontier Radar Candidates Logged (for Future Sweeps)

### Fresh arXiv (`2026-11-30`)
- **`2611.35988v1` (`math.CO`):** *A $d$-Degree Erdős–Ko–Rado Theorem for Cross-Intersecting Families in Finite Vector Spaces* — High-value bridge candidate to `coding-discrete-information-geometry` & `sunflower-base-certificates` (watch for $q$-analog Hoffman/Delsarte degree-$d$ sharpness in Sweep #10).
- **`2611.36034v1` (`cs.CC`):** *Counting Is Easier than Optimizing Exponential Bounds in Ordered Quota Systems* — Bridges to monotone counting circuits (Contribution #8) and `game-equilibrium-offset-oscillation-geometry`.
- **`2611.36059v1` (`math.AC, math.CO`):** *The Nevo–Peeva conjecture on powers of edge ideals* — Commutative algebra / graph combinatorics.
- **`2611.35830v1` (`math.ST, cs.CC, math.PR`):** *Degree-$o(n)$ optimality of Approximate Message Passing* — Bridges to `paper151-sharp-low-degree-spectral-tests` & `stochastic-martingale-markov-geometry`.
- **`2611.36070v1` (`cs.GT, cs.CC, math.OC`):** *Optimal prices for profit-maximizing envy-free allocations with general utilities* — Bridges to `game-equilibrium-offset-oscillation-geometry`.
- **`2611.35992v1` (`math.CO`):** *Hamilton Cycles In Graphs of Rank 3 (classical group cases (I))* — Classical group combinatorics.
- **`2611.35985v1` (`cond-mat.stat-mech, cs.CC`):** *Solution-Space Geometry of Logarithmic-Width $K$-SAT and Self-Referential Hardness*.
- **`2611.35972v1` (`math.CO, cs.DM`):** *Coloring Variants on Split, Starlike and Well-Partitioned Chordal Graphs*.
- **`2611.35945v1` (`cs.DS, cs.CC`):** *The Advice Complexity of Online AdWords with Hard Budgets*.

### Fresh GitHub Lean 4 Ecosystem Repos
- **`Verilean/sparkle` (191★, `Lean`):** Type-safe formally verifiable HDL compiler in Lean 4 — worth watching for hardware-verified certificate pipelines.
- **`deterministicstatemachine/dsm` (11★, `Lean`):** Local device-verified state machine in Lean 4.
