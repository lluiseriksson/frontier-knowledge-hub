# Sweep #4716 — Structure & Geometry of the Ingleton Region for Pairs of Random Variables (`arXiv:2612.04559`, Cycle #342)

- **Date:** 2026-12-04
- **Paper:** *On the Structure and Geometry of the Ingleton Region for Pairs of Random Variables*, `arXiv:2612.04559` (`cs.IT` / `math.PR`)
- **Contribution:** [#4614 — `contributions/2026-12-04_ingleton_region/NOTE.md`](../contributions/2026-12-04_ingleton_region/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4741` | **Lemma ID:** `LEM-2026-12-04-333315702`
- **Verification:** **CLEAN PASS** — pure-stdlib symbolic prime-logarithm entropy verifier `OVERALL: ALL PASS` (SHA-256 `f92d143eaf28e01c83d26519f3fedaac29dd146bc4f4c30001f274229e87a84e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Ringing Bells & Necklace Exact Scores (`eq:ing`, `conj:n4`):** Verified `sq(abcd) = -(5/2)log(2) + (3/2)log(3) < 0` on ringing bells; constructed full 4-variable joint distributions for `n=4, 6`, verified `eq:1`–`eq:6` identities symbolically, solved Lagrange `eq:8` (`x0=4/5, x1=1/5`), and reduced `n=4` optimal score to `log(4/5)` identically.
2. **Symmetric Binary Erasure Channels Across All Regimes (`sec:examples`, `conj:half`):** Confirmed `z(0,0)=0` for `p<=1/4`, `z_p(0,0)=log(2)-h(2p)` for `p in [1/4, 1/2]`, and at `p=1/2`, `alpha*beta=1/2` boundary independence with `alpha*beta<=1/2 => alpha+beta<=3/2`.
3. **Stabilized Fekete Subadditivity & MMRV Bound (`T1`–`T20`):** Formalized 10-term Ingleton identity, `z_{2n} <= 2 z_n`, Lagrange optimality ratio, erasure determinant `2 - AB`, and MMRV `Et + It >= I(a,b)` in Lean 4.
