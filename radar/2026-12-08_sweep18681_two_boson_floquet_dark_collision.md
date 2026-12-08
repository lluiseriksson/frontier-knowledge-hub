# Sweep #18681 — Two-Boson Floquet Sideband Peak U_* = sqrt(v_i v_f) and Dark Nodes (`arXiv:2612.09796`, Cycle #1564)

- **Date:** 2026-12-08
- **Paper:** *Two-particle collisions reveal a driven site invisible to single particles*, `arXiv:2612.09796` (`Quantum Physics & Many-Body Floquet Scattering (quant-ph, cond-mat.quant-gas)`)
- **Contribution:** [#17414 — `contributions/2026-12-08_two_boson_floquet_dark_collision/NOTE.md`](../contributions/2026-12-08_two_boson_floquet_dark_collision/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18711` | **Lemma ID:** `LEM-2026-12-08-333316923`
- **Verification:** **CLEAN PASS** — python -W error verify_two_boson_floquet_dark_collision.py -> CHECKS=81/81, OVERALL: ALL PASS; lean -DwarningAsError=true TwoBosonFloquetDarkCollision.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `dc966e7e318a7c75e281b2971e45fd369d0590724dad7bbe746577e6a897173a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q(sqrt(3)) field and rational Pythagorean trig verification of C_{fi} = sin(Q)*(V_f - V_i)/(2 J^2 d_i d_f D) proving finite-momentum dark directions when V_f = V_i
Exact derivation of Fig. 2 channel peaks |F|^2 = 1/3 (RR) vs 1/75 (RL) at geometric-mean repulsion U_* = sqrt(v_i v_f) and wave-packet ratio R(U_A)/R(U_B) = 77/45
Exact verification of U <-> v_i*v_f/U intensity duality, below-threshold dark accessibility 14.5 < 16, and merged quartic b^5 vs cubic b^3 aperture crossover integral
