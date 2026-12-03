# Sweep #671 — Minimal Degree-12/13 Monotonicity Certificates & +17.4% Global Margin Upgrade for the 1+2 Goldbach Finite Sieve (`arXiv:2612.02559`)

- **Date:** 2026-12-03
- **Opportunity ID:** `OPP-2026-12-03-694`
- **Lemma ID:** `LEM-2026-12-03-14765`
- **Contribution #:** 655
- **Target Paper:** Nero Ziyu Li & Zihao Shen, *"Improved sieve for the finite range of the $1+2$ Goldbach problem"*, `arXiv:2612.02559` (`math.NT`)
- **Contribution Directory:** `contributions/2026-12-03_goldbach_1plus2_sieve_sharp/`

## Key Mathematical Advances & Verification
1. **Minimal Monotonicity Certificates (`2.17x` smaller degree):** Replaces the paper's 27-coefficient degree-26 polynomial for `-(E + S_3)'` with a 13-coefficient **degree-12** certificate (`E + R_1 + T_{3,3}`) AND a 14-coefficient **two-term degree-13** certificate (`E + T_{5,3}`) certifying `E + S_5` strictly decreasing on `[90, infty)` (plus exact cubic threshold `L >= 117` for `E` alone).
2. **`+17.4%` Global Uniform Margin Upgrade (`0.00030 -> 0.000352`) & Earlier Positivity (`L = 269`):** Using `S_5` on `[90, 285]` boosts `[200, 285]` from `317` to `410` ppm (`+29.3%`), and moving the handoff from `L = 280` (`310.64` ppm) to `L = 285` (`431.77` ppm, `+39.0%`) lifts the global Theorem 2.2 uniform margin on `[42.83, 4600]` from `0.00030` to `0.000352` with zero change to the sieve weights. Also certifies exact positivity onset `M_upper(268) < 0 < M_upper(269)`.
3. **Complete Exact-Q & Lean 4.36.0 Audit:** `verify_goldbach_1plus2_sieve_sharp.py` (`ALL PASS`, `1.179s`, zero floats, SHA-256 `f8d23fa9ecee2c8cca44d9e0246fd26931fbcf2cc4e1317c0794a4440aa5db4b`) + `Goldbach1Plus2SieveSharp.lean` (20 Lean 4.36.0 theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
