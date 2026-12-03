# Sweep #2156 — Mode-Adaptive PWM Strategy for Grid-Connected and Islanded Microgrid Inverters: Constructive Lean 4 Universal `SVPWM`-vs-`SPWM` DC-link voltage-utilization theorem (`V_svpwm² = Vdc²/3 > Vdc²/4 = V_spwm²`) (`arXiv:2612.03129`)

- **Date (UTC):** 2026-12-03T22:41:19Z
- **Original author(s):** Adarsha Bohara, Pratik Pandey, Bishal Rijal, Rohan Khatiwada ([arXiv:2612.03129](https://arxiv.org/abs/2612.03129))
- **Contribution:** `contributions/2026-12-03_microgrid-svpwm-lean` (#2087)
- **Verification:** Python `0/0/0` (`c035f2f54678989a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal `SVPWM`-vs-`SPWM` DC-link voltage-utilization theorem (`V_svpwm² = Vdc²/3 > Vdc²/4 = V_spwm²`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Mode-Adaptive Microgrid Inverters: Exact `SVPWM` vs `SPWM` `4/3` Voltage-Utilization Gain) (`0/0/0`):** exact arithmetic audit (`c035f2f54678989a`).
