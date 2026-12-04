# Sweep #3497 — Design Optimization of Fixed-Configuration Fully Actuated Multirotors: Constructive Lean 4 Universal 6-DoF actuation bound proving any fully-actuated fixed-tilt multirotor with `6 <= nRot` rotors strictly exceeds an underactuated quadrotor (`4 < nRot`) and carries `nRot - 6` redundant actuators (`6 + (nRot - 6) = nRot`) (`arXiv:2612.01240`)

- **Date (UTC):** 2026-12-04T07:17:12Z
- **Original author(s):** Mohssen E. Elshaar, Alan F. Lynch ([arXiv:2612.01240](https://arxiv.org/abs/2612.01240))
- **Contribution:** `contributions/2026-12-03_fully-act-uav-lean` (#3396)
- **Verification:** Python `0/0/0` (`5d99361005c6315d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 6-DoF actuation bound proving any fully-actuated fixed-tilt multirotor with `6 <= nRot` rotors strictly exceeds an underactuated quadrotor (`4 < nRot`) and carries `nRot - 6` redundant actuators (`6 + (nRot - 6) = nRot`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Fully-Actuated Multirotor Six-DOF Minimum-Rotor Redundancy Conservation) (`0/0/0`):** exact arithmetic audit (`5d99361005c6315d`).
