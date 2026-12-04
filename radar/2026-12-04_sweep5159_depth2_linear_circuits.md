# Sweep #5159 — New Perspectives on Depth-2 Linear Circuits (`arXiv:2612.05835`, Cycle #348)

- **Date:** 2026-12-04
- **Paper:** *New Perspectives on Depth-2 Linear Circuits*, `arXiv:2612.05835` (`cs.CC`)
- **Contribution:** [#5013 — `contributions/2026-12-04_depth2_linear_circuits/NOTE.md`](../contributions/2026-12-04_depth2_linear_circuits/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5184` | **Lemma ID:** `LEM-2026-12-04-333315708`
- **Verification:** **CLEAN PASS** — pure-stdlib zero-float rational Taylor + Lemma A.12 reciprocal + Thm 10.6(b)-(c) wrapper + GSS Q(sqrt(5)) secant verifier OVERALL: ALL PASS (SHA-256 `9ce956c7805e32da78d50622c602bcb2f6511559c93553019e330ea6df8c1186`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Disjointness R_1, OV & Depth-4 Bounds (`Thm thm:r1-bounds`, `Thm thm:star`, `Lem lem:r1-reciprocal`):** Verified R_1^{tensor 4} PAR structure, isolated d_delta < 1.2 (`log2(d_delta) in (0.2626480, 0.2626481)`, `log2(sqrt(2)+arsinh 1) in (1.1988632, 1.1988633)`) with outward-rounded rational Taylor bounds, and verified `Lem lem:r1-reciprocal` trichotomy (`T_nu + T_{1/nu} >= 2 mu`).
2. **Exact Integer Half-Stars Circuits & Subset Sum (`Thm thm:pm-halfstars`, `Prop prop:pm-wrapper`, `Thm thm:ss-main`):** Verified item (b) (`xi=1/6250`, exact crossing tilts `tau_- = 4795863/14594926` & `tau_+ = 204137/405074`, positive `eq:pm-orientation` & wrapper margins `> 5e-8`) and item (c) (`xi=49/250000`, Subset Sum exponent `1124951/2250000 < 0.49998`).
3. **Generalized Subset Sum Interval Secants (`Thm thm:gss-secant`):** Proved exact algebraic identities `B_1 = 5/3` and `B_2 = (1 + 4 sqrt(5))/5 < sqrt(5)` in `Q(sqrt(5))`.
