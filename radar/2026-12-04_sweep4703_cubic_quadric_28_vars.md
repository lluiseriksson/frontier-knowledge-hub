# Sweep #4703 — Rational Points on Cubic and Quadric Intersections in `n >= 28` Variables (`arXiv:2612.04433`, Cycle #329)

- **Date:** 2026-12-04
- **Paper:** *Rational points on intersections of cubic and quadric hypersurfaces*, `arXiv:2612.04433` (`math.NT`)
- **Contribution:** [#4601 — `contributions/2026-12-04_cubic_quadric_28_vars/NOTE.md`](../contributions/2026-12-04_cubic_quadric_28_vars/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4728` | **Lemma ID:** `LEM-2026-12-04-333315689`
- **Verification:** **CLEAN PASS** — pure-stdlib zero-float `Fraction` verifier `OVERALL: ALL PASS` (SHA-256 `345adb57877ca5635c7a57ddb9e81e7c16f5cc044f6678874e5b077a6e7b9eea`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Critical Weyl Exponent Balancing & Minor-Arc Decay (`LPa`–`LPe`, `T2`–`T11`):** Verified exact `eta0 = 1/43` from `eta0 + (37/6)*eta0 = 1/6` at `Q_1 = P^{4/3}`, `R = P^{1/3}`, `q_1 q_2 ~ P^{5/3}`, confirming all six decay exponents are strictly positive (`LPa: 1/43`, `LPb: 17/86`, `LPc: 7/3`, `LPd: 1117/903`, `LPe_1: 103/215`, `LPe_2: 17/258`) for all `n >= 28` symbolically in Lean (`T4`, `T5`, `T6`, `T7`, `T8`, `T9`, `T11`) and exhaustively across `28 <= n <= 80` in Python.
2. **Exact Phase Transition `n=27 -> n=28` (`T3`, `T12`–`T13`, `T15`, `T20`):** Verified `LPa` fails at `n=27` by `+12/11` (`254/11 - 22`) and `LPb` fails by `+19/22`, whereas `n >= 28` clears `-1/6` (`137/6` vs `23`), and quadratic indicator `G(n) = 1 + 13n/24 - n^2/48` crosses zero between `G(27) = +7/16` and `G(28) = -1/6`, `G(29) = -13/16`.
3. **Major Arcs & `p`-adic Hyperbolic Splitting (`lem:SJ`, `T1`, `T14`, `T16`–`T19`):** Verified major-arc series tail `Y^{7/6 - n/12 + eps}` (`n >= 15`), major error `(11 - n)/40 = -17/40`, Lewis's theorem via `12` hyperbolic planes (`2*12 + 4 = 28 <= n`), and exact scaled `24n` identities in `lem:LPd`.
