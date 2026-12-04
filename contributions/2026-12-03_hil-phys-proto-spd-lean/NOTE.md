# API-driven Physical Prototypes: Constructive Lean 4 Universal HIL wall-clock savings theorem proving physical execution (`tPhys < tSim`) across `n > 0` cycles saves exact `n * (tSim - tPhys) > 0` simulation time

- **Original Paper:** Axel Sauer, Tim Kraus, Ingo Feldner, [arXiv:2612.01757](https://arxiv.org/abs/2612.01757)
- **Date (UTC):** 2026-12-04T02:34:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`48700487bfe93382`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hil_phys_proto_spd.py`](src/verify_hil_phys_proto_spd.py), [`lean/HilPhysProtoSpd.lean`](lean/HilPhysProtoSpd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Axel Sauer, Tim Kraus, Ingo Feldner ([arXiv:2612.01757](https://arxiv.org/abs/2612.01757), *API-driven Physical Prototypes*) study API-driven Physical Prototypes.

## Our Verified Contribution

1. **Universal HIL wall-clock savings theorem proving physical execution (`tPhys < tSim`) across `n > 0` cycles saves exact `n * (tSim - tPhys) > 0` simulation time (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (API-Driven Physical Prototype vs Cycle-Accurate Simulation Wall-Clock Savings) (Python `0/0/0`, `48700487bfe93382`):** exact-Q/integer verification.
