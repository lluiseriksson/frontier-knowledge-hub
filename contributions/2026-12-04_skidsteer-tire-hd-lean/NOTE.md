# Characterization and Modeling of Tire Compliance Effects on the Heading Error of Heavy Skid-Steer Robots Turning in Place: Constructive Lean 4 Universal Tire-Compliance Heading-Error Reduction proving positive compliance correction `gain >= 1` with `eComp + gain = eRigid` implies `eComp < eRigid`

- **Original Paper:** William Fecteau, Julien Lépine, Gerald Steinbauer-Wagner, François Pomerleau, [arXiv:2612.00362](https://arxiv.org/abs/2612.00362)
- **Date (UTC):** 2026-12-04T12:06:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8885a78ba7e52ff3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_skidsteer_tire_hd.py`](src/verify_skidsteer_tire_hd.py), [`lean/SkidsteerTireHd.lean`](lean/SkidsteerTireHd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

William Fecteau, Julien Lépine, Gerald Steinbauer-Wagner, François Pomerleau ([arXiv:2612.00362](https://arxiv.org/abs/2612.00362), *Characterization and Modeling of Tire Compliance Effects on the Heading Error of Heavy Skid-Steer Robots Turning in Place*) study Characterization and Modeling of Tire Compliance Effects on the Heading Error of Heavy Skid-Steer Robots Turning in Place.

## Our Verified Contribution

1. **Universal Tire-Compliance Heading-Error Reduction proving positive compliance correction `gain >= 1` with `eComp + gain = eRigid` implies `eComp < eRigid` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Heavy Skid-Steer Tire-Compliance Heading Error Reduction) (Python `0/0/0`, `8885a78ba7e52ff3`):** exact-Q/integer verification.
