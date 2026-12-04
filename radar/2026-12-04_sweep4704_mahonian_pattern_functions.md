# Sweep #4704 — Mahonian Pattern Functions: Exhaustive 432,180-Space Search & Anchored Classification (`arXiv:2612.05763`, Cycle #330)

- **Date:** 2026-12-04
- **Authors & Paper:** Eric Babson & Einar Steingrímsson, *Mahonian pattern functions*, `arXiv:2612.05763` (`math.CO`)
- **Contribution:** [#4602 — `contributions/2026-12-04_mahonian_pattern_functions/NOTE.md`](../contributions/2026-12-04_mahonian_pattern_functions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4729` | **Lemma ID:** `LEM-2026-12-04-333315690`
- **Verification:** **CLEAN PASS** — pure-integer Python verifier `OVERALL: ALL PASS` (SHA-256 `1adab4d383ad261e97dd3b901c8cb2984ffe416e2432afac6fbcf3a162250356`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Exhaustive `432,180`-Function Search (`sec:three-search`, `Thm family-four`, `T1`, `T4`–`T5`):** Independently enumerated all `180 * 7^4 = 432,180` candidate linear combinations of `(21)` plus the 12 one-dash 3-patterns, confirming **177** pass Mahonicity through `S_4`, **112** fail at `S_5`, and **65** survive through `S_5` (sharp testing bound `5`).
2. **Exact Identities & Nonnegative Anchored Rewritings Across `S_1..S_6` (`873` permutations, `T3`, `T6`–`T7`, `T12`):** Verified all `24` Table A signed functions match the `65` survivors, stay Mahonian on `S_1..S_6`, fail open nonnegativity on exact `(sigma, tau)` deletion witnesses, and agree pointwise on `S_1..S_6` with the `20` anchored length-3 expressions and length-4 expressions `F_44`, `F_46`, plus `G = comaj - des + n - ell`.
3. **Rational Obstruction Certificate Over All `116` Anchored 3-Patterns (`Lem six-value-obstruction`, `T8`–`T11`, `T13`–`T14`):** Verified `F(123) + 4 F(1342) + F(1432) + 2 F(15423) - F(12543) - 2 F(14523) >= 0` holds simultaneously on all `116` anchored patterns (`29` open x `4` endpoint modes), while `F_46` evaluates to `-2`, excluding any nonnegative real 3-expression (`T13`–`T14` cone separation theorem in Lean 4).
