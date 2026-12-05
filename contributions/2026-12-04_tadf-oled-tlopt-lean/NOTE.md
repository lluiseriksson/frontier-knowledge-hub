# Transport Layer-Driven Optimization of Color and Efficiency in TADF OLEDs for Large-Area Applications: Constructive Lean 4 Universal OLED Photon Budget proving total electrically injected excitons `pTot` partitioned into externally outcoupled photons `1 <= pEqe` and internal waveguide/quenching losses `pLoss` (`pEqe + pLoss = pTot`) satisfies `pLoss < pTot` and `pTot - pEqe = pLoss`.

- **Original Paper:** Manish Kumar, Jawid Nikan, Luiz Pereira, [arXiv:2611.33933](https://arxiv.org/abs/2611.33933)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5579123ebe4b106`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tadf_oled_tlopt.py`](src/verify_tadf_oled_tlopt.py), [`lean/TadfOledTlopt.lean`](lean/TadfOledTlopt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manish Kumar, Jawid Nikan, Luiz Pereira ([arXiv:2611.33933](https://arxiv.org/abs/2611.33933), *Transport Layer-Driven Optimization of Color and Efficiency in TADF OLEDs for Large-Area Applications*) study Transport Layer-Driven Optimization of Color and Efficiency in TADF OLEDs for Large-Area Applications.

## Our Verified Contribution

1. **Universal OLED Photon Budget proving total electrically injected excitons `pTot` partitioned into externally outcoupled photons `1 <= pEqe` and internal waveguide/quenching losses `pLoss` (`pEqe + pLoss = pTot`) satisfies `pLoss < pTot` and `pTot - pEqe = pLoss`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Large-Area TADF OLED Outcoupled-Photon EQE vs Waveguide/Non-Radiative Loss Split) (Python `0/0/0`, `e5579123ebe4b106`):** exact-Q/integer verification.
