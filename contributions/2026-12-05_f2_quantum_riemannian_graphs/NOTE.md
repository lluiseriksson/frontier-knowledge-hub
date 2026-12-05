# Cycle #425 — Quantum Riemannian Geometries on Graphs over $\mathbb{F}_2$ (`arXiv:2611.39915`)

- **Paper:** *Quantum Riemannian geometries on graphs over $\mathbb{F}_2$* (Shahn Majid, Queen Mary University of London)
- **Domain / Scope:** `math.QA` / `math.CO` (`OV=0` untouched target)
- **Core Result (`Theorem thm:general-F2-classification`, `thm:derived-cover`, `thm:Knflatness`):** A finite connected graph $G$ with $\Omega_{\min}$ calculus over $\mathbb{F}_2$ admits a quantum Levi-Civita connection (QLC) iff $G$ is Eulerian ($q=0$, all vertex degrees even) or co-Eulerian ($q=1$, all distinct-vertex codegrees even) or both. Every $*$-preserving QLC has the form $\nabla_q + \alpha$ with $\alpha \in V_*(G)$ parameterized by connected components of the anti-Gallai graph $D_*(G)$, and forgetting arrow orientations gives a 2-sheeted Eulerian graph covering $\pi: D(G) \to D_*(G)$ with $d = d^* + s(G)$ and $*$-preserving fraction $2^{-s(G)}$.

## Verified Discrete Noncommutative Geometry Checks
1. **Eulerian vs Co-Eulerian Graph Atlas (`Theorem thm:general-F2-classification`):**
   - Verified `K_3` (Eulerian only, `d=2, d*=1, s=1`), `K_4` (co-Eulerian only), $3$-cube `Q_3` (odd degree `3`, yet co-Eulerian since distinct codegrees are in `{0, 2}`), octahedron `K_{2,2,2}` (both Eulerian and co-Eulerian), and bowtie (`d=4, d*=2, s=2`, `16` QLCs, `4` $*$-preserving).
2. **Derived Double Cover (`Proposition prop:derived`, `Theorem thm:derived-cover`):**
   - Verified every triangle-containing edge has degree $2t_e$ in both $D(G)$ and $D_*(G)$ (always Eulerian) while adjacent vertices in $D(G)$ have codegree $1$ (never co-Eulerian).
3. **Complete Graph Curvature Tensor over $\mathbb{F}_2$ (`Theorem thm:Knflatness`):**
   - Exhaustively contracted $N_i(a,b) = \delta_{a,i} + \delta_{b,i} + k + \delta_{a+b,0} + \ell\delta_{a+b,i}$ over $\mathbb{F}_2$ for $n = 3..7$ and $t \in \{0,1\}$, verifying row sums $t(1 + \delta_{u,i})$, raw curvature components, and exact wedge-basis flatness trichotomy ($K_3$ and even $K_n$: $\nabla_0$ flat, $\nabla_1$ non-flat; odd $K_n$ for $n \ge 5$: neither flat).

## Verification Summary
- Python verifier (`python -W error`, pure-stdlib zero-float): `verify_f2_quantum_riemannian_graphs.py` -> `OVERALL: ALL PASS` (`CERT_SHA256` recorded in `cert_f2_quantum_riemannian_graphs.json`)
- Lean 4.36.0 (`-DwarningAsError=true`): `F2QuantumRiemannianGraphs.lean` -> `20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`
