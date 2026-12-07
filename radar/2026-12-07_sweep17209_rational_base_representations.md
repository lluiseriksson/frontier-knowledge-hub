# Sweep #17209 — Rational Base Numeration (`arXiv:2612.06707`, Cycle #1427)

- **Date:** 2026-12-07
- **Paper:** *Counting representations in a rational base with unbounded digits*, `arXiv:2612.06707` (`math.NT`)
- **Contribution:** [#16097 — `contributions/2026-12-07_rational_base_representations/NOTE.md`](../contributions/2026-12-07_rational_base_representations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17239` | **Lemma ID:** `LEM-2026-12-07-333316786`
- **Verification:** **CLEAN PASS** — verify_rational_base_representations.py verified b_{3/2}(2*(3/2)^j) = j+1 (j=0..6) and b_{5/3}(3*(5/3)^j) = j+1 (j=0..5) via exact Fraction DP (SHA-256 `ceeaf349a4e826cb0d43f7dd79d154b15cf92c39529b7dd4ed00101f5d3d8046`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized `regime_dichotomy` and `regime_disjoint` partitioning rational bases `beta = p/q > 1` into `beta < 2` (`p < 2q`) vs `beta >= 2` (`p >= 2q`) in zero-axiom Lean 4.36.0.
- Exhaustively counted Diophantine representations in Lean (`countRepsScaled2 3 2 {8, 12, 18} = {1, 2, 3}`) and up to `j = 6` in Python.
- Verified `b_beta(q * beta^j) = j + 1` surjectivity onto N for `beta = 3/2, 5/3` vs sparse `beta = 5/2` counts (`thm:main`).
