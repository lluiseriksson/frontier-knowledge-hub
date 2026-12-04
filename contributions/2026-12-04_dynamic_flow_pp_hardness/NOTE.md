# Exact Zero-Float Verification of `arXiv:2612.05707` — Hardness of Bounded-Cost Dynamic Flow in a Fixed Graph

Source paper: `arXiv:2612.05707` (Naoyuki Kamiyama, *Hardness of the Bounded-Cost Dynamic Flow Problem in a Fixed Graph*).

## Verified Statements and Exact Algebraic/Combinatorial Implementations

1. **NAND Gate Encoding & Base-4 Linearization (`lem:nand-gate-encoding`, `lem:base-four-equivalence`, `lem:zero-partition-count`)**
   - Exhaustively verified that $y_1 + y_2 + 2y_3 + y_4 = 1$ over $\mathbb{S}^4 = \{-1,+1\}^4$ uniquely determines $(y_3, y_4)$ from $(y_1, y_2)$ with $y_3 = \operatorname{NAND}(y_1, y_2)$.
   - Compiled `MajoritySat` instances (2- and 3-variable YES/NO/unsatisfiable benchmarks) into NAND circuits and base-4 weight vectors $b, b^\ast, w \in \mathbb{N}^N$, verifying across all $2^N$ sign vectors that $\langle b, x\rangle = b^\ast$ holds iff the residual cascade vanishes term by term, yielding $Z(w) = 2 \cdot \#\mathrm{SAT}(\mathbf{Var}, \mathcal{C})$ and $\#\mathrm{SAT} > 2^{n-1} \iff Z(w) > 2^n$.

2. **Multiset Decomposition & Closed-Form Absolute-Sum Identity (`lem:middle-multiset`, `lem:outer-sum-increments`, `lem:P-closed-form`, `lem:absolute-sum-identity`)**
   - Explicitly enumerated the $2^{\ell+1}$-element multiset $U = \{-(L-1),\dots,-1,0,0,1,\dots,L-1\}_{\mathrm{mult}}$, verified step differences $\mathcal{O}^*(z+1)-\mathcal{O}^*(z) = 4z-2$ ($z\in[L-1]$) and quadratic closed form $\mathcal{P}(z) = 12L^2 + 6z^2 + 2(1-\mathbf{1}_{\{z=0\}})$, and confirmed $\mathcal{A}(\alpha) = C - 2 Z(w)$ bit-for-bit across all $2^\sigma$ vectors in $\mathbb{S}^\sigma$.

3. **Rotation Parameters, Coprimality, Antisymmetry, & Period-Height Approximation (`alg:construct-rotation-parameters`, `lem:rotation-coprimality`, `lem:height-half-period-antisymmetry`, `lem:height-sum-approximation`)**
   - Verified `Algorithm 1` invariants $\gcd(M_k, d_k) = 1$, $\kappa_k < M_k/2$, and $M \le 2^\sigma(H+1)^\sigma$ up to large circuits ($\sigma = 20$).
   - Executed full $[M-1]_0$ residue walks on exact $\sigma=2$ parameter instances $\alpha \in \{(2,2),(2,4),(4,6)\}$ in exact `int`/`Fraction` arithmetic, confirming complete residue permutation, periodicity $\beta(z+M)=\beta(z)$, half-period antisymmetry $\beta(i+M/2) = -\beta(i)$, extreme values $\pm\alpha([\sigma])/2$, balanced plateau counts $|I_\gamma| = \prod (H-\alpha_j)$, and exact gap separation $|T/Q - \mathcal{A}(\alpha)| < 1$.

## Machine-Checked Artifacts
- Pure-stdlib exact `int`/`Fraction` verifier: [`verify_dynamic_flow_pp_hardness.py`](verify_dynamic_flow_pp_hardness.py)
- Machine-readable certificate: [`cert_dynamic_flow_pp_hardness.json`](cert_dynamic_flow_pp_hardness.json)
- Constructive Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`): [`DynamicFlowPpHardness.lean`](DynamicFlowPpHardness.lean)
