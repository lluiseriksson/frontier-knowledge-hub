# HARP: Rethinking ATPG-Augmented On-Chip Random Patterns to Enhance Test Efficiency: Constructive Lean 4 Universal ATPG-Augmented Fault-Coverage Gain proving adding `fAtpg >= 1` hard-to-detect faults to random-pattern coverage `fRand + fAtpg = fCov <= fTot` strictly increases coverage `fRand < fCov` and strictly lowers undetected faults `fTot - fCov < fTot - fRand`

- **Original Paper:** Md Rezoan Ferdous, Aritra Dasgupta, Sudipta Paria, Swarup Bhunia, [arXiv:2612.04797](https://arxiv.org/abs/2612.04797)
- **Date (UTC):** 2026-12-04T18:59:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ed031c43f93f546`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_harp_atpg_rand.py`](src/verify_harp_atpg_rand.py), [`lean/HarpAtpgRand.lean`](lean/HarpAtpgRand.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Md Rezoan Ferdous, Aritra Dasgupta, Sudipta Paria, Swarup Bhunia ([arXiv:2612.04797](https://arxiv.org/abs/2612.04797), *HARP: Rethinking ATPG-Augmented On-Chip Random Patterns to Enhance Test Efficiency*) study HARP: Rethinking ATPG-Augmented On-Chip Random Patterns to Enhance Test Efficiency.

## Our Verified Contribution

1. **Universal ATPG-Augmented Fault-Coverage Gain proving adding `fAtpg >= 1` hard-to-detect faults to random-pattern coverage `fRand + fAtpg = fCov <= fTot` strictly increases coverage `fRand < fCov` and strictly lowers undetected faults `fTot - fCov < fTot - fRand` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HARP ATPG-Augmented On-Chip Random Pattern Fault-Coverage Monotonicity) (Python `0/0/0`, `6ed031c43f93f546`):** exact-Q/integer verification.
