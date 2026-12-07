# arXiv:2612.06677 (`cs.DS`) — Approximation Algorithms for Weighted Dial-a-Ride

- **Title:** Approximation Algorithms for Weighted Dial-a-Ride
- **Authors:** Junhui Ye (Hangzhou Dianzi University), Yong Chen (Hangzhou Dianzi University), Zhi-Zhong Chen (Tokyo Denki University)
- **arXiv ID:** `2612.06677`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Deterministic $(1 - e^{-1/2} - \varepsilon)$-Approximation (`CONFIGURATION`):** For offline maximum-revenue Dial-a-Ride with a unit-capacity server, common deadline $T$, arbitrary nonnegative rational revenues, symmetric direct travel times $\ell_{uv}$ (possibly non-metric, with shortest-path distances $d_{uv} \le \ell_{uv}$), and service durations $\sigma_\alpha \ge d_{s_\alpha f_\alpha}$, skeleton enumeration + arborescence packing + bounded-excess configurations achieve a deterministic $(1 - e^{-1/2} - \varepsilon)$-approximation, improving the previous factor-$5$ ($1/5$) SBP bound without $T \ge 2t_{\max}$.
2. **Tight Uniform Weighted Matching Guarantee (`WEIGHTED-TWOCHAIN`):** When travel times are uniform and endpoints distinct, residue-class grouping modulo $3$ drops the lightest residue class to retain $\ge 2/3$ of optimal revenue in chains of size $\le 2$, solvable via maximum-weight matching (beating the $1/2$ greedy baseline).
3. **Hardness Boundary ($823/824$):** Unless $\mathrm{P} = \mathrm{NP}$, no deterministic polynomial-time algorithm achieves a ratio strictly exceeding $823/824$, even for uniform travel times and unit revenues.

## Verification Artifacts
- Exact Python verifier: `verify_weighted_dial_a_ride_approx.py` (pure stdlib `Fraction` verification of shortest-path metric closure $d_{uv} \le \ell_{uv}$ on non-metric direct travel graphs, exact Taylor rational bracket proving $1/5 < 1 - e^{-1/2} < 2/3 < 823/824$, modulo-$3$ two-chain revenue retention $\ge 2/3$, and concrete non-metric Dial-a-Ride schedule simulation).
- Formal Lean 4.36.0 module: `lean/WeightedDialARideApprox.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
