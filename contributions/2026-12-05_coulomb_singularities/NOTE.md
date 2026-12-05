# From 5d Coulomb Branch to Isolated Singularities: Rank 2 & 3 SCFTs (`arXiv:2612.06085`)

- **Author:** Yi-Nan Wang (Peking University)
- **Cycle:** #441 (`2026-12-05`)
- **Domain:** `hep-th` / `math.AG` (`7,780` cumulative Lean 4.36.0 theorems)
- **OV=0 Check:** Verified `2612.06085` absent from `radar`, `contributions`, `ledger`, `dispatch/agent_opportunities.json` prior to formalization.

## Exact Algebraic Geometry Verification (`verify_coulomb_singularities.py`)

Executed cleanly under `python -W error` using exact rational power series, integer Smith-minor gcds, and multi-cutoff weighted Nakayama jet-space Gaussian elimination over $\mathbb{F}_{101}$ (zero floats anywhere):
`CERT_SHA256=88218fc0d4d374e489ddb35f6a7c68965e93eaec3d5ab91b25d17a127228e358` (`OVERALL: ALL PASS`).

1. **Del Pezzo Rank-1 & Rank-2 Riemann–Roch Hilbert Series (`Eqs. 759–874`):**
   - Verified $1 + \frac{1}{2}n(n+1)d$ equals $(1+(d-2)t+t^2)/(1-t)^3$ through $t^{12}$ for $d=1..9$ and exact rational rewrites for $d=1..5$.
   - Verified Coulomb branch volumes & Riemann–Roch Hilbert series for Rank-2 `#45` ($Sp(2)+7\mathbf{F}$, $\mathrm{vol}_1(1/2)=0$, $D^2 = 5/4$) and `#39` ($\mathrm{vol}_1(1/3)=0$, $D^2 = 4/3$) plus `Table t:summary` totals (`64` rank-2, `264` rank-3).
2. **Rank-3 Toric `#1` ($\mathbb{C}^3/\mathbb{Z}_7(1,1,5)$) Complete Algebraic Verification (`Eqs. 896–934`):**
   - Verified $E^3 = 13$ from intersection tensor $T$, $\mathbb{Z}_7$-invariance of all 14 minimal Hilbert basis generators, exact vanishing of all 65 binomial relations (`45` $2\times 2$ minors + `20` cross-relations), all three vertex weight histograms (`T4`: $2^1,3^{16},4^{40},5^8$; `T2`: $2^{36},4^{18},6^{11}$; `T1`: $2^6,4^{38},6^{21}$), and $\gcd = 7$ of the $3\times 3$ minors of the pairing relation matrix ($\Gamma^{(1)} \cong \mathbb{Z}_7$).
3. **Rank-2 $E_6$ (`#55`) Non-Quasihomogeneous Milnor & Tjurina Numbers (`Eq. 107 & Eq. 1037`):**
   - Via stabilized Nakayama elimination across weighted cutoffs $W \in \{14, 16, 18\}$ for $(w, x, y, z) = (1, 2, 2, 2)$ over $\mathbb{F}_{101}$, certified:
     - $E_6$ deformed Seifert cone (`Eq. 107`): $\mu = 41$, $\tau = 38 < \mu$, $d_H = (\mu + 7)/2 = 24$,
     - Rank-1 $E_6$ parent $W$: $\mu = 16$; naive sextic $x^3+y^3+z^3+w^6$: $\mu = 40$,
     - Exact weighted blow-up chart polynomial identity (`Eq. 1037`).

## Constructive Zero-Axiom Lean 4.36.0 Proof (`CoulombSingularities.lean`)

- `20` public `theorem`s verified under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`.
- Covers `Table t:summary` partitions, Rank-1 $E_n$ flavor ranks, Rank-2 `#45`/`#39` degree checks, Rank-3 `#1` $E^3=13$, 65-binomial histograms, $\mathbb{Z}_7$ weights and minor determinants, Rank-2 $E_6$ Milnor/Tjurina/Higgs numbers, and universal Riemann–Roch parity `n*(n+1) % 2 = 0`.
