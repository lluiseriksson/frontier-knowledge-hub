# Exact Realization & Fiber Geometry of PNNs for $A_n$ and $D_n$ Singularities (`arXiv:2612.06174`)

- **Authors:** O. R. Akkol, A. B. Softa, N. E. Şengezer, M. Tosun
- **Cycle:** #439 (`2026-12-05`)
- **Domain:** `math.AG` / `math.AC` (`7,740` cumulative Lean 4.36.0 theorems)
- **OV=0 Check:** Verified `2612.06174` absent from `radar`, `contributions`, `ledger`, `dispatch/agent_opportunities.json` prior to formalization.

## Exact Algebraic & Finite-Field Verification (`verify_an_dn_pnn_fibers.py`)

Executed cleanly under `python -W error` with exact integer/finite-field arithmetic over $\mathbb{F}_p$ (zero floats anywhere):
`CERT_SHA256=83ff9dc6152c253c3ee27b499722dc625b1bf5ff2b7605440697982f1365863e` (`OVERALL: ALL PASS`).

1. **Homogenized $A_n$ Minimal-Width Realization & Jacobians (`n = 2..8`, Prop. `An-explicit-decomposition`, Thm. `thm:waring-stratum-excess`):**
   - Explicitly constructed all $W = 2n+1$ linear forms & scalar outputs from $n$-th roots of unity $\zeta \in \mathbb{F}_p^\times$ ($p \in \{41, 43\}$) for $f_n = z^{n+1} - s^{n-1}xy$.
   - Verified coefficient-by-coefficient polynomial equality $N_\theta \equiv f_n \pmod p$ and computed exact full Jacobian Gaussian ranks $(d\Phi)_\theta$ across $n = 2..8$:
     - `rank(dPhi) = 6n + 6` (`18, 24, 30, 36, 42, 48, 54`),
     - `dim ker(dPhi) = 4n - 1` (`7, 11, 15, 19, 23, 27, 31`),
     - `delta_W(A_n) = 2n - 2 = 2*mu(A_n) - 2` (`2, 4, 6, 8, 10, 12, 14`).
2. **Homogenized $D_n$ Four-Block Certificates & `Table tab:Dn-cert` (`n = 8, 9, 10`):**
   - Verified exact realizations $N_\theta \equiv D_n^{\mathrm h} = s^{n-3}x^2 + s^{n-4}y^2z + z^{n-1}$ and full Jacobian ranks on the paper's exact prime fields:
     - $n = 8$ ($\mathbb{F}_{541}$, $\rho = 7$): $W = 20$, $\operatorname{rank} d\Phi = 66$, $\dim\ker = 34$, $\delta_W = 14$.
     - $n = 9$ ($\mathbb{F}_{211}$, $\rho = 49$): $W = 24$, $\operatorname{rank} d\Phi = 78$, $\dim\ker = 42$, $\delta_W = 18$.
     - $n = 10$ ($\mathbb{F}_{337}$, $\rho = 40$): $W = 28$, $\operatorname{rank} d\Phi = 90$, $\dim\ker = 50$, $\delta_W = 22$.

## Constructive Zero-Axiom Lean 4.36.0 Proof (`AnDnPnnFibers.lean`)

- `20` public `theorem`s verified under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`.
- Covers minimal width $2n+1$, quadratic & cubic polarizations over $\mathbb{Z}$, $A_n$ block spans/ranks/excess $\delta_W(A_n) = 2\mu(A_n) - 2$, $D_n$ four-block certificate width $4n - 12$, central root-of-unity filter condition ($n \ge 8$), $D_n$ rank-nullity/excess $\delta_W(D_n) = 4\mu(D_n) - 18$, Milnor roundtrips, and diagonal stabilizer nondegeneracy.
