# Delay-Robust Tracking Control of Quadruped Robots via Adaptive Error Bounds: Constructive Lean 4 Universal Delay-Tracking Error Envelope proving that reducing actuator delay `tau' <= tau` under bounded velocity `vMax` and base tracking error `e0` (`e0 + tau * vMax <= eLim`) preserves safety envelope `e0 + tau' * vMax <= eLim`

- **Original Paper:** Gerardo Flores, [arXiv:2612.04944](https://arxiv.org/abs/2612.04944)
- **Date (UTC):** 2026-12-04T18:59:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`de794d0747ffbb78`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_delay_rob_quad.py`](src/verify_delay_rob_quad.py), [`lean/DelayRobQuad.lean`](lean/DelayRobQuad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gerardo Flores ([arXiv:2612.04944](https://arxiv.org/abs/2612.04944), *Delay-Robust Tracking Control of Quadruped Robots via Adaptive Error Bounds*) study Delay-Robust Tracking Control of Quadruped Robots via Adaptive Error Bounds.

## Our Verified Contribution

1. **Universal Delay-Tracking Error Envelope proving that reducing actuator delay `tau' <= tau` under bounded velocity `vMax` and base tracking error `e0` (`e0 + tau * vMax <= eLim`) preserves safety envelope `e0 + tau' * vMax <= eLim` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Delay-Robust Quadruped Tracking Adaptive Error-Envelope Bound) (Python `0/0/0`, `de794d0747ffbb78`):** exact-Q/integer verification.
