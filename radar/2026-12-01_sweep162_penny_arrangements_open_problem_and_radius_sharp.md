# Sweep #162 — Penny-Arrangements: Fixed-Center Open Problem Dichotomy (Collinear QCQP vs. $n=3$ Non-Convexity) & Explicit Finite-Radius 8-Circle Realization (`arXiv:2611.41704`)

- **Date:** 2026-12-01
- **Target Paper:** Lukas Bachmann, Lucas Meijer, Tillmann Miltzow, Rosna Paul, Soeren Terziadis, & Sofia Vazquez Alferez, *"What can you draw with one coin? $\exists\mathbb{R}$-completeness of Penny-Arrangements"* (`arXiv:2611.41704`, `cs.CG`, `math.CO`).
- **Contribution Folder:** `contributions/2026-12-01_penny_arrangements_open_problem_and_radius_sharp/`
- **Opportunity ID:** `OPP-2026-12-01-186`

## Key Results Verified
1. **Structural Dichotomy for the Paper's Explicit Open Problem (Lines 567–571, Fixed-Center Pseudocircle Circularizability):**
   - Complete **collinear** fixed-center arrangements reduce in squared radii $u_i = r_i^2$ to a **strict convex QCQP (solvable in P)** (linear radical axes + convex quadratic crossing constraints).
   - Non-collinear fixed-center arrangements fail convexity already at minimal **$n = 3$** on the 5–5–6 acute triangle: `rA = (13/4, 4, 9/4)` and `rB = (13/4, 9/4, 4)` lie in $T_+$ (`F = +34393/589824 > 0`) while **BOTH** their $r$-midpoint (`F = -43095/262144 < 0`) and $u$-midpoint (`F = -50623/65536 < 0`) fall strictly into $T_-$, disconnecting the constant-perimeter slice (0-axiom Lean cert!).
2. **Explicit Finite-Radius Bound $r > \frac{4 R_B^2}{3\delta}$ & Live 8-Circle 48-Crossing Realization:** Made Section 3.3 constructive with exact sagitta & parallelogram proofs in Lean and verified all `48` crossings (`24` inner + `24` outer) across all `8` circles of a Pythagorean 4-line arrangement in exact zero-float arithmetic.

## Verification Artifacts
- Python verifier (`python -W error`, zero-float): `verify_penny_arrangements_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `cb48efbb915db5bfd4dda24bfac673f9599c314c7b92ae55de2057398aae2314`.
- Lean 4.36.0 (`-DwarningAsError=true`): `PennyArrangementsSharp.lean` -> `EXIT 0` (`1.12s`), `6/6` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1/6` 0-axiom).
