# Sweep #6493 — Small-Cap Decoupling Cuts Circle/Divisor Exponent To 293/940 & New Hull Pairs (`arXiv:2611.41762`, Cycle #461)

- **Date:** 2026-12-05
- **Paper:** *Small cap decoupling, exponential sums and lattice points*, `arXiv:2611.41762` (`math.NT / math.CA`)
- **Contribution:** [#6280 — `contributions/2026-12-05_smallcap_circle_divisor/NOTE.md`](../contributions/2026-12-05_smallcap_circle_divisor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6518` | **Lemma ID:** `LEM-2026-12-05-333315821`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `cc97acca66f0dae9ea2a6cd3d095e363c96609ec58684db2317511cb48ff9e3b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 293/940 beats CGZZ (209/670 by 3/12596), Huxley (131/416 by 313/97760), and 1/3 (by 61/2820), plus all 11 Table tab:close & 8 Table tab:watt LP exponents (identifying stricter feasible maxima -481/3290 and -9/329 inside HM^9>=T^4).
Checked infinite family (k_d,l_d) for d=4..50 and universal polynomial gaps 3d+2 > 0 & 2(d^3-2d^2-6d-1) > 0, exceptional collinear pair (89/2395, 4061/4790), and (2/217, 1213/1302) sitting 23/4557 outside hull H.
Confirmed optimal shift parameters (T=P^94, rho=P^61, J_0=P^4), fractional binomials C(1/2,5)=7/256 & C(1/2,6)=-21/1024, and Jacobian 147/256 < 3/4 across 20 zero-axiom Lean 4.36.0 theorems.
