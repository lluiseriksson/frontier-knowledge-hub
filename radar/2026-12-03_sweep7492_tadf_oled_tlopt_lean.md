# Sweep #7492 — Transport Layer-Driven Optimization of Color and Efficiency in TADF OLEDs for Large-Area Applications: Constructive Lean 4 Universal OLED Photon Budget proving total electrically injected excitons `pTot` partitioned into externally outcoupled photons `1 <= pEqe` and internal waveguide/quenching losses `pLoss` (`pEqe + pLoss = pTot`) satisfies `pLoss < pTot` and `pTot - pEqe = pLoss`. (`arXiv:2611.33933`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Manish Kumar, Jawid Nikan, Luiz Pereira ([arXiv:2611.33933](https://arxiv.org/abs/2611.33933))
- **Contribution:** `contributions/2026-12-04_tadf-oled-tlopt-lean` (#7224)
- **Verification:** Python `0/0/0` (`e5579123ebe4b106`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal OLED Photon Budget proving total electrically injected excitons `pTot` partitioned into externally outcoupled photons `1 <= pEqe` and internal waveguide/quenching losses `pLoss` (`pEqe + pLoss = pTot`) satisfies `pLoss < pTot` and `pTot - pEqe = pLoss`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Large-Area TADF OLED Outcoupled-Photon EQE vs Waveguide/Non-Radiative Loss Split) (`0/0/0`):** exact arithmetic audit (`e5579123ebe4b106`).
