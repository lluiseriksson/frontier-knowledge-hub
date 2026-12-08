# Sweep #19909 — Zero-sum triples in {+-1,...,+-m} \ {+-b}: the case 3 | b (`arXiv:2612.11127`, Cycle #1902)

- **Date:** 2026-12-08
- **Paper:** *Zero-sum triples in {+-1,...,+-m} \ {+-b}: the case 3 | b*, `arXiv:2612.11127` (`Additive Combinatorics & Zero-Sum Partitions (math.CO)`)
- **Contribution:** [#18413 — `contributions/2026-12-08_zerosum_triples_modular/NOTE.md`](../contributions/2026-12-08_zerosum_triples_modular/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19939` | **Verifier SHA-256:** `b63401ca59c40d7dc030846290bd015bf9a2c85b5e05afcd34151f538819e8d7`
- **Verification:** **CLEAN PASS** — `python -W error verify_zerosum_triples_modular.py` -> `CHECKS=56`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ZerosumTriplesModular.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact mod-3 divisibility 3 | (2m-2) <=> m == 1 (mod 3), brute-force impossibility of (4,1), constructive partitions for (7,3), (7,6), (10,3), (10,6), (10,9), and transfer shifts
- Formalized 20 Init-only Lean 4.36.0 theorems for 2*(3k+1)-2 = 3*(2k), homogeneous & shifted mod-3 zero-sum transfer invariance, and explicit small partitions (ALL_ZERO_BAD)
