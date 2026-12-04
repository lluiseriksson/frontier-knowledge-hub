# Cycle #330 — Signed & Anchored Mahonian Pattern Functions (`arXiv:2612.05763`)

- **Source:** `arXiv:2612.05763` (`math.CO`), Eric Babson and Einar Steingrímsson, *Mahonian pattern functions* (`mahonian-pattern-functions-final.tex`, 2,490 lines).
- **Node / Lane:** `msi-knowledge-scout` (`frontier-knowledge-hub-msi2`), `OV = 0` confirmed across `radar`, `contributions`, `ledger`, `dispatch/agent_opportunities.json`.
- **Headline Result:** Complete classification of signed Mahonian 3-functions in `(21)` plus the 12 one-dash 3-patterns: all **$432,180 = 180 \cdot 7^4$** candidates reduce to **177** passing through $S_4$ and **65** passing through $S_5$, proving sharpness of testing bound $5$ (112 fail at $S_5$). Allowing anchored patterns (`116` patterns of length $\le 3$ from `29` open $\times 4$ endpoint rules) reduces **53** of the 65 to nonnegative integral 3-expressions while **12** strictly require length 4 (e.g., $F_{44}, F_{46}, F_{59}, F_{61}$ and $\overline{H^r}, \overline{H^c}$), verified by exact rational evaluation obstructions such as `Lemma six-value-obstruction`.

## Audit & Exhaustive Verification Summary

1. **Full `432,180`-Candidate Exhaustive Search Reproduced (`sec:three-search`, `Thm family-four`):**
   - Eliminating `(1-23)` and `(2-31)` via the two 6-term one-dash upgrading identities leaves 10 patterns partitioned into 6 underlying-$S_3$ pairs and 4 signed difference directions on $\{1243, 2134, 3142, 3241\}$.
   - Pure integer iteration over all $180 \cdot 7^4 = 432,180$ parameterizations reproduces the exact paper counts: **177** pass Mahonicity on $S_4$, **112** are first eliminated on $S_5$, and **65** survive $S_5$ cleanly.
2. **Exact Identities, Symmetries & Nonnegative Rewritings Across $S_1 \dots S_6$ (`873` permutations):**
   - Verified all 24 signed Table A functions (`02`..`62`) match the 65 survivors, satisfy the `10`-class symmetry table (`F, F^{rc}, \overline{F^r}, \overline{F^c}`), violate open nonnegativity at the stated `(sigma, tau)` endpoint-deletion witnesses, and are Mahonian through $S_6$.
   - Verified all **20** length-3 nonnegative anchored expressions (`02`–`41`, `45`, `47`–`58`, `60`, `62`) and length-4 expressions `F_{44} = [2-1) + (1-23) + Q`, `F_{46} = [2-1) + (12-3) + Q` agree pointwise on all $873$ permutations in $S_1 \dots S_6$.
   - Verified `Lemma G-mahonian` (`G = comaj - des + n - \ell`), `(crossings)`, and upgrading identities across all $S_1 \dots S_6$.
3. **Obstruction Certificate Across All 116 Anchored $\le 3$-Patterns (`Lemma six-value-obstruction`):**
   - Verified `P(123) + 4 P(1342) + P(1432) + 2 P(15423) - P(12543) - 2 P(14523) >= 0` holds simultaneously for **all 116** anchored patterns (`29` open $\times 4$ endpoint constraints), whereas $F_{46}$ evaluates to `1 + 4 + 0 + 2 - 3 - 6 = -2 < 0`.

## Verdict
- **CLEAN PASS.** The complete `432,180`-function search, `177 -> 65` $S_5$ filtration, `53/12` length split, all `24` signed identities across $S_1 \dots S_6$, and `116`-pattern obstruction bound verify with zero discrepancies in pure-integer Python (`-W error`, `OVERALL: ALL PASS`) and zero-dependency Lean 4.36.0 (`20/20`, `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).
