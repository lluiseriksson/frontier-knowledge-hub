# StealthDrift: Stealthy Physical Mislocation Attack against Vision-based Autonomous Driving Systems: Constructive Lean 4 Universal Stealthy Drift Accumulation Bound proving stealthy per-frame drift `dStep >= 1` sustained over `tFrames >= 2` frames accumulates strictly beyond single-frame cap `dStep < dStep * tFrames`

- **Original Paper:** Jiarui Li, Joseph Brewington, Qingzhao Zhang, Z. Morley Mao, [arXiv:2612.00358](https://arxiv.org/abs/2612.00358)
- **Date (UTC):** 2026-12-04T12:06:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a2358685e77e8e26`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stealthdrift_pos.py`](src/verify_stealthdrift_pos.py), [`lean/StealthdriftPos.lean`](lean/StealthdriftPos.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiarui Li, Joseph Brewington, Qingzhao Zhang, Z. Morley Mao ([arXiv:2612.00358](https://arxiv.org/abs/2612.00358), *StealthDrift: Stealthy Physical Mislocation Attack against Vision-based Autonomous Driving Systems*) study StealthDrift: Stealthy Physical Mislocation Attack against Vision-based Autonomous Driving Systems.

## Our Verified Contribution

1. **Universal Stealthy Drift Accumulation Bound proving stealthy per-frame drift `dStep >= 1` sustained over `tFrames >= 2` frames accumulates strictly beyond single-frame cap `dStep < dStep * tFrames` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (StealthDrift Cumulative Physical Mislocation Growth Bound) (Python `0/0/0`, `a2358685e77e8e26`):** exact-Q/integer verification.
