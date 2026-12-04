# StyleWarp: Phase-Aligned Gait Models for Stylized, Velocity-Controllable Robot Locomotion: Constructive Lean 4 Universal Periodic-Gait Phase Invariance proving advancing phase `phi` by any integer number `k` of stride cycles `P >= 1` leaves wrapped gait phase identically unchanged `(phi + k * P) % P = phi % P` inside `[0, P)`

- **Original Paper:** David Müller, Sammy Christen, Dario Mylonopoulos, Moritz Bächer, [arXiv:2612.06111](https://arxiv.org/abs/2612.06111)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`54c09b554e066232`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stylewarp_gait.py`](src/verify_stylewarp_gait.py), [`lean/StylewarpGait.lean`](lean/StylewarpGait.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

David Müller, Sammy Christen, Dario Mylonopoulos, Moritz Bächer ([arXiv:2612.06111](https://arxiv.org/abs/2612.06111), *StyleWarp: Phase-Aligned Gait Models for Stylized, Velocity-Controllable Robot Locomotion*) study StyleWarp: Phase-Aligned Gait Models for Stylized, Velocity-Controllable Robot Locomotion.

## Our Verified Contribution

1. **Universal Periodic-Gait Phase Invariance proving advancing phase `phi` by any integer number `k` of stride cycles `P >= 1` leaves wrapped gait phase identically unchanged `(phi + k * P) % P = phi % P` inside `[0, P)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (StyleWarp Periodic Gait Phase-Wrapping Modular Invariance) (Python `0/0/0`, `54c09b554e066232`):** exact-Q/integer verification.
