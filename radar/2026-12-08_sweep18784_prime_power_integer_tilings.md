# Sweep #18784 — Complete CRT Fibre Classification, Partition Counts & Canonical Minimal Tile for p^k Tilings (`arXiv:2611.22849`, Cycle #1667)

- **Date:** 2026-12-08
- **Paper:** *Tilings of integer sets of prime-power cardinality*, `arXiv:2611.22849` (`Additive Combinatorics, Integer Tilings & Cyclotomic Divisibility (math.NT, math.CO)`)
- **Contribution:** [#17517 — `contributions/2026-12-08_prime_power_integer_tilings/NOTE.md`](../contributions/2026-12-08_prime_power_integer_tilings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18814` | **Lemma ID:** `LEM-2026-12-08-333317026`
- **Verification:** **CLEAN PASS** — python -W error verify_prime_power_integer_tilings.py -> CHECKS=174/174, OVERALL: ALL PASS; lean -DwarningAsError=true PrimePowerIntegerTilings.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `3cba9fe3cc3127c57420c8aeaf47d1234491621a955e20c9d62100779238fbc5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive enumeration of Example ex:tile-partitions-24 (A={0,3,12,15}, P=8, D=3, Delta=(3,3)): all 512 tilings in Z_24 and 504 exact-period 24 tilings matching counts 2x60 + 6x64
Exact Z[x] cyclotomic criterion verification M(A)={Pd : d|D} (thm:periods) and exact fundamental period Pd/|H_B| (thm:classification)
Exact verification of canonical minimal-diameter tile A* (thm:canonical) confirming A*(x)|A(x) and (p-1) sum Q_i Delta_i <= diam(A) alongside 20 Lean 4.36.0 theorems
