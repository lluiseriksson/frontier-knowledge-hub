# Sweep #19253 — Non-Abelian Short Base Blocks & S(2,6,v) Spectrum Classification for v < 1000 (`arXiv:2612.11212`, Cycle #1691)

- **Date:** 2026-12-08
- **Paper:** *Difference families of block size 6 over non-abelian groups*, `arXiv:2612.11212` (`Design Theory & Finite Group Combinatorics (math.CO)`)
- **Contribution:** [#17862 — `contributions/2026-12-08_k6_nonabelian_difference_families/NOTE.md`](../contributions/2026-12-08_k6_nonabelian_difference_families/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19283` | **Lemma ID:** `LEM-2026-12-08-333317050`
- **Verification:** **CLEAN PASS** — python -W error verify_k6_nonabelian_difference_families.py -> CHECKS=75/75, OVERALL: ALL PASS; lean -DwarningAsError=true K6NonabelianDifferenceFamilies.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `3c820d9db7ea42663679f438acd2f98ac7de6ab7b4d52d201a353309b859c790`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact verification of Theorem 1.2 odd-order non-normal order-3 criterion and full match against all 18 point-regular (v=21 mod 30) and 19 1-rotational (v-1=15 mod 30) orders < 1000
Explicit group-law check in F_p rtimes Z_3 (p=7,13,19,37) confirming H union Hb has exact stabilizer H (|H|=3) and |partial Delta(B)| = 10 partial differences
Formalized |G|-|N|=30f+10s short-block forcing congruences, mod-15/mod-30 admissibility divisibility, and Z_7 rtimes Z_3 non-normal witness across 20 Lean 4.36.0 theorems
