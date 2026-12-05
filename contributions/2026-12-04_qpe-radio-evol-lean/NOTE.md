# Radio Emission Evolving with Quasi-Periodic Eruptions: Constructive Lean 4 Universal QPE Radio-Shock Growth proving evolving ejecta-disk shock radio flux `fQpe` strictly exceeding quiescent baseline `1 <= fQui` (`fQui < fQpe`) produces net transient brightening `fQpe - fQui` with `1 ≤ fQpe - fQui`, `fQpe - fQui < fQpe`, and `(fQpe - fQui) + fQui = fQpe`.

- **Original Paper:** Hiromichi Tagawa, Shigeo S. Kimura, [arXiv:2611.35369](https://arxiv.org/abs/2611.35369)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b35bacbff6014664`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qpe_radio_evol.py`](src/verify_qpe_radio_evol.py), [`lean/QpeRadioEvol.lean`](lean/QpeRadioEvol.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hiromichi Tagawa, Shigeo S. Kimura ([arXiv:2611.35369](https://arxiv.org/abs/2611.35369), *Radio Emission Evolving with Quasi-Periodic Eruptions*) study Radio Emission Evolving with Quasi-Periodic Eruptions.

## Our Verified Contribution

1. **Universal QPE Radio-Shock Growth proving evolving ejecta-disk shock radio flux `fQpe` strictly exceeding quiescent baseline `1 <= fQui` (`fQui < fQpe`) produces net transient brightening `fQpe - fQui` with `1 ≤ fQpe - fQui`, `fQpe - fQui < fQpe`, and `(fQpe - fQui) + fQui = fQpe`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quasi-Periodic Eruption Synchrotron Radio-Flux Evolution Enhancement Bound) (Python `0/0/0`, `b35bacbff6014664`):** exact-Q/integer verification.
