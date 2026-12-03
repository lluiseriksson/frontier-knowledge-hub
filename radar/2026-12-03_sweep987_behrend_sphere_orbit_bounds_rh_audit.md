# Frontier Radar — Sweep #987: Behrend Digit Spheres, Frobenius Orbit Bounds & Alpöge–Claude RH Audit (`arXiv:2612.00887`)

- **Date:** 2026-12-03
- **Paper:** Leonidas Askianakis, *Recombining earlier mathematics in an AI-assisted proof: The Alpöge–Claude Lean proof of the Riemann hypothesis* ([arXiv:2612.00887](https://arxiv.org/abs/2612.00887), `math.NT`)
- **Contribution:** `#957` — [`contributions/2026-12-03_behrend_sphere_orbit_bounds_rh_audit/NOTE.md`](../contributions/2026-12-03_behrend_sphere_orbit_bounds_rh_audit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1010` | **Ledger ID:** `LEM-2026-12-03-14799`

## Key Verified Deliverables

1. **NEW Sharpened Lemma 2 (Coprime Carry-Free Base Theorem):** Dividing by $\gcd(|i|,|j|)$ strictly sharpens Askianakis's base bound from $B > 2L(d-1)$ to $B > (2L-1)(d-1)$ for all $L \ge 2$ (saving $d-1$ per digit, factor $(2L/(2L-1))^s$ in $B^s$), paired with a 4-line pure-integer non-collinearity proof in arbitrary dimension.
2. **NEW Universal 4-Digit Collision Family at $B = (L+1)(d-1)$:** For all $L\ge 1, d\ge 2$, $u=(0,1,d-1,0)$, $v=(d-1,0,0,1)$, $w=(d-1,1,0,0)$ share sphere $(d-1)^2+1$ and collide via $(i,j)=(-L,1)$, proving 100% sharpness of $B>2(d-1)$ ($L=1$) and our sharpened $B>3(d-1)$ ($L=2$)!
3. **Full Audit of Frobenius Orbits, Lemma 1, Common Host & Appendix A:** Both $\mathbb{Z}/n\mathbb{Z}$ orbit bounds (`4,686` high-ord, `1,355` low-ord), Alon–Shapira rational constant margin $(3\cdot 131)^2 > 2\cdot 192^2$, discrete `Lemma 1`, 2-element `Bool` common-host counterexample, 4-node DAG exact rational PageRank, $g_{16}=8785/19274$, and exact Sec. 7.1 catch (`8,197,645 - 2,292 = 8,195,353`, `53` non-pilot explicit tags).
4. **Verification:** Pure-Python zero-float `ALL PASS` (`15 ms`, SHA-256 `31cc6fd358218b626a00e30735c0f5ceea8dae9827600c93358dfeee84fba7ca`) + Lean 4.36.0 `20/20` (`2.93 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `5` axiom-free `[]`).
