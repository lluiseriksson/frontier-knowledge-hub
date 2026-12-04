# Propellant Transport Modeling of Atmosphere-Breathing Electric Propulsion Using a DSMC-Centered Numerical Framework: Constructive Lean 4 Universal VLEO station-keeping equivalence proving nonnegative net along-track thrust margin (`0 <= F_t - F_d`) holds IFF ABEP thrust compensates or exceeds atmospheric drag (`F_d <= F_t`)

- **Original Paper:** Geonwoong Moon, Minwoo Yi, Eunji Jun, [arXiv:2612.02467](https://arxiv.org/abs/2612.02467)
- **Date (UTC):** 2026-12-04T04:50:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`643babd08448456b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_abep_vleo_drag_comp.py`](src/verify_abep_vleo_drag_comp.py), [`lean/AbepVleoDragComp.lean`](lean/AbepVleoDragComp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Geonwoong Moon, Minwoo Yi, Eunji Jun ([arXiv:2612.02467](https://arxiv.org/abs/2612.02467), *Propellant Transport Modeling of Atmosphere-Breathing Electric Propulsion Using a DSMC-Centered Numerical Framework*) study Propellant Transport Modeling of Atmosphere-Breathing Electric Propulsion Using a DSMC-Centered Numerical Framework.

## Our Verified Contribution

1. **Universal VLEO station-keeping equivalence proving nonnegative net along-track thrust margin (`0 <= F_t - F_d`) holds IFF ABEP thrust compensates or exceeds atmospheric drag (`F_d <= F_t`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VLEO Atmosphere-Breathing Electric Propulsion Sustained Drag-Compensation Criterion) (Python `0/0/0`, `643babd08448456b`):** exact-Q/integer verification.
