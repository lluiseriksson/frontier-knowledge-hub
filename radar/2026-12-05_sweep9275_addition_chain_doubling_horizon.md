# Sweep #9275 — Effective Stabilization of Shortest Addition Chains under Repeated Doubling (`arXiv:2611.37265`, Cycle #622)

- **Date:** 2026-12-05
- **Paper:** *Effective Stabilization of Shortest Addition Chains under Repeated Doubling*, `arXiv:2611.37265` (`Analytic Combinatorics, Addition Chains & String Assembly Index`)
- **Contribution:** [#8941 — `contributions/2026-12-05_addition_chain_doubling_horizon/NOTE.md`](../contributions/2026-12-05_addition_chain_doubling_horizon/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9305` | **Lemma ID:** `LEM-2026-12-05-333315981`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 311 exact integer max-flow horizon, scalar doubling, level-4 family, and string-assembly ladder checks PASS (`FIBONACCI_BLOCK_IDENTITY_CHECKS`, `SCALAR_HORIZON_PC_CHECKS`, `LEVEL4_EXTREMAL_FAMILIES`, `STRING_ASSEMBLY_TRANSFER_CHECKS`); Lean 4.36.0 `AdditionChainDoublingHorizon.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `fe0304a45b8a796510992a72a5b308479deeb3f55289f1f89a49e12d14de39c1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Two-Path Max-Flow Horizon (`Theorem as:paths10`):** Bounds normalized excess attainment by $t \le c - 2\min(v, c) + 2(L - P_c(n))$ and $n 2^{f+q} \le q 2^{m+a} J_{f+3}$ via exact Fibonacci block composition $2J_{b+c+3} - J_{b+3}J_{c+3} = J_b J_c$, giving scalar horizons $H(191, 4) = 2\,228\,421$ ($K(191)=1$) and multiplier witness $K(12623)=3$.
**Sharp Level-Four Entry & String Assembly Transfer (`Theorem dmain:sharp`, `Corollary bridge:ladder`):** Certifies infinite extremal rays $83\cdot 2^{k+2}+71$ ($m=170\,055$ at $k=9$) and $1157\cdot 2^{k-2}+67$ ($w=7$), plus dyadic string assembly invariance ($P^{2^8\cdot 170055}$ and $P^{2^9\cdot 170055}$ both assembly index $34$) and block penalty $\Delta_{(7,191)}(t)=t+4$.
**Exact Verification:** First check lines `verify_addition_chain_doubling_horizon.py` passed `311` exact integer checks (`CERT_SHA256=fe0304a45b8a796510992a72a5b308479deeb3f55289f1f89a49e12d14de39c1`) and `AdditionChainDoublingHorizon.lean` compiled with `THM_COUNT=20` and `BAD_AXIOMS=0` on `ovh-compute`.
