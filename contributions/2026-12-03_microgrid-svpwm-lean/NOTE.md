# Mode-Adaptive PWM Strategy for Grid-Connected and Islanded Microgrid Inverters: Constructive Lean 4 Universal `SVPWM`-vs-`SPWM` DC-link voltage-utilization theorem (`V_svpwm² = Vdc²/3 > Vdc²/4 = V_spwm²`)

- **Original Paper:** Adarsha Bohara, Pratik Pandey, Bishal Rijal, Rohan Khatiwada, [arXiv:2612.03129](https://arxiv.org/abs/2612.03129)
- **Date (UTC):** 2026-12-03T22:41:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c035f2f54678989a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_microgrid_svpwm.py`](src/verify_microgrid_svpwm.py), [`lean/MicrogridSvpwm.lean`](lean/MicrogridSvpwm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adarsha Bohara, Pratik Pandey, Bishal Rijal, Rohan Khatiwada ([arXiv:2612.03129](https://arxiv.org/abs/2612.03129), *Mode-Adaptive PWM Strategy for Grid-Connected and Islanded Microgrid Inverters*) study Mode-Adaptive PWM Strategy for Grid-Connected and Islanded Microgrid Inverters.

## Our Verified Contribution

1. **Universal `SVPWM`-vs-`SPWM` DC-link voltage-utilization theorem (`V_svpwm² = Vdc²/3 > Vdc²/4 = V_spwm²`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mode-Adaptive Microgrid Inverters: Exact `SVPWM` vs `SPWM` `4/3` Voltage-Utilization Gain) (Python `0/0/0`, `c035f2f54678989a`):** exact-Q/integer verification.
