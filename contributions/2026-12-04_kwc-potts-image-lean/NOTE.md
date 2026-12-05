# From the Kobayashi-Warren-Carter model to the Potts model in image analysis: Constructive Lean 4 Universal Variational Fidelity-Interface Dominance proving positive data-fidelity (`1 <= eFid`) and Potts-interface (`1 <= eInt`) energies strictly lower-bound total functional energy `max eFid eInt < eFid + eInt`

- **Original Paper:** Yoshikazu Giga, Hirotoshi Kuroda, Jun Okamoto, Koya Sakakibara, [arXiv:2612.04984](https://arxiv.org/abs/2612.04984)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5631bd36e5f446dc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kwc_potts_image.py`](src/verify_kwc_potts_image.py), [`lean/KwcPottsImage.lean`](lean/KwcPottsImage.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yoshikazu Giga, Hirotoshi Kuroda, Jun Okamoto, Koya Sakakibara ([arXiv:2612.04984](https://arxiv.org/abs/2612.04984), *From the Kobayashi-Warren-Carter model to the Potts model in image analysis*) study From the Kobayashi-Warren-Carter model to the Potts model in image analysis.

## Our Verified Contribution

1. **Universal Variational Fidelity-Interface Dominance proving positive data-fidelity (`1 <= eFid`) and Potts-interface (`1 <= eInt`) energies strictly lower-bound total functional energy `max eFid eInt < eFid + eInt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Kobayashi-Warren-Carter to Potts Variational Energy Dominance) (Python `0/0/0`, `5631bd36e5f446dc`):** exact-Q/integer verification.
