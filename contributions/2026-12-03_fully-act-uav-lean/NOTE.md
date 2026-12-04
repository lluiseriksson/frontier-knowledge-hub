# Design Optimization of Fixed-Configuration Fully Actuated Multirotors: Constructive Lean 4 Universal 6-DoF actuation bound proving any fully-actuated fixed-tilt multirotor with `6 <= nRot` rotors strictly exceeds an underactuated quadrotor (`4 < nRot`) and carries `nRot - 6` redundant actuators (`6 + (nRot - 6) = nRot`)

- **Original Paper:** Mohssen E. Elshaar, Alan F. Lynch, [arXiv:2612.01240](https://arxiv.org/abs/2612.01240)
- **Date (UTC):** 2026-12-04T07:17:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5d99361005c6315d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fully_act_uav.py`](src/verify_fully_act_uav.py), [`lean/FullyActUav.lean`](lean/FullyActUav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohssen E. Elshaar, Alan F. Lynch ([arXiv:2612.01240](https://arxiv.org/abs/2612.01240), *Design Optimization of Fixed-Configuration Fully Actuated Multirotors*) study Design Optimization of Fixed-Configuration Fully Actuated Multirotors.

## Our Verified Contribution

1. **Universal 6-DoF actuation bound proving any fully-actuated fixed-tilt multirotor with `6 <= nRot` rotors strictly exceeds an underactuated quadrotor (`4 < nRot`) and carries `nRot - 6` redundant actuators (`6 + (nRot - 6) = nRot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fully-Actuated Multirotor Six-DOF Minimum-Rotor Redundancy Conservation) (Python `0/0/0`, `5d99361005c6315d`):** exact-Q/integer verification.
