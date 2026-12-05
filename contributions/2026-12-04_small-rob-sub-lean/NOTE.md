# Systematic study of the performance of small robots on controlled laboratory substrates: Constructive Lean 4 Universal Substrate-Slip Conservation proving nominal rigid-ground stride speed `vNom` partitioned into actual granular-substrate forward speed `vEff` and yielding-substrate slip loss `1 <= vSlp` (`vEff + vSlp = vNom`) satisfies `vEff < vNom` and `vNom - vEff = vSlp`.

- **Original Paper:** Chen Li, Aaron M. Hoover, Paul Birkmeyer et al., [arXiv:2611.33702](https://arxiv.org/abs/2611.33702)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9ce68e6fa20b8b8b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_small_rob_sub.py`](src/verify_small_rob_sub.py), [`lean/SmallRobSub.lean`](lean/SmallRobSub.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chen Li, Aaron M. Hoover, Paul Birkmeyer et al. ([arXiv:2611.33702](https://arxiv.org/abs/2611.33702), *Systematic study of the performance of small robots on controlled laboratory substrates*) study Systematic study of the performance of small robots on controlled laboratory substrates.

## Our Verified Contribution

1. **Universal Substrate-Slip Conservation proving nominal rigid-ground stride speed `vNom` partitioned into actual granular-substrate forward speed `vEff` and yielding-substrate slip loss `1 <= vSlp` (`vEff + vSlp = vNom`) satisfies `vEff < vNom` and `vNom - vEff = vSlp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Granular-Substrate Small-Robot Forward-Speed vs Slip-Loss Kinematic Partition) (Python `0/0/0`, `9ce68e6fa20b8b8b`):** exact-Q/integer verification.
