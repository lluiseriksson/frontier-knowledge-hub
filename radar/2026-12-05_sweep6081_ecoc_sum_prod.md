# Sweep #6081 — ECOC Sum Vs Product Decoding MAP-Consistency And Hadamard Reversal Margin (`arXiv:2611.33044`, Cycle #451)

- **Date:** 2026-12-05
- **Paper:** *When Is Product Decoding of ECOC MAP-Consistent? Pair Structure and the n-vs-Rest Codes*, `arXiv:2611.33044` (`cs.LG`)
- **Contribution:** [#5905 — `contributions/2026-12-05_ecoc_sum_prod/NOTE.md`](../contributions/2026-12-05_ecoc_sum_prod/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6106` | **Lemma ID:** `LEM-2026-12-05-333315811`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `8a5b810ab6def97ebbc79c548cda4679753dfc4b4edd1db1717add84ac52df15`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked 10 code matrices in exact integer arithmetic: Hadamard M=4 matches Half-vs-Half pair structure while Hadamard M=8, Paley-12, and M=16 have 0 paired columns across all class pairs despite being equidistant.
Certified Sylvester invisible class k*=a^b on M=8,16,32 and bias distribution (+3/5 on 1/4, -1/5 on 3/4) with moments (0, 3/25, 6/125) and Paley-12 row deletion to M=10 equal/unequal weight equidistant codes.
Bracketed the dimension-independent worst-case reversal margin deltaBar in exact Q via log-equivalence to 181749957/10^10 < deltaBar < 181749958/10^10 plus 20 zero-axiom Lean 4.36.0 theorems.
