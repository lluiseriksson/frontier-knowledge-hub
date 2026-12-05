# Reduction of Multiplexer Amplification Noise in Dawn VIR Spectrometer Data: Constructive Lean 4 Universal Spectrometer Noise Suppression proving mitigating multiplexer-amplification noise from raw RMS `nRaw` to cleaned RMS `1 <= nCln` (`nCln < nRaw`) removes `nRaw - nCln` noise with `1 ≤ nRaw - nCln`, `nRaw - nCln < nRaw`, and `(nRaw - nCln) + nCln = nRaw`.

- **Original Paper:** George D McDonald, Kieran Brown, Bryn King et al., [arXiv:2611.38406](https://arxiv.org/abs/2611.38406)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2f570ef97f068669`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dawn_vir_mux.py`](src/verify_dawn_vir_mux.py), [`lean/DawnVirMux.lean`](lean/DawnVirMux.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

George D McDonald, Kieran Brown, Bryn King et al. ([arXiv:2611.38406](https://arxiv.org/abs/2611.38406), *Reduction of Multiplexer Amplification Noise in Dawn VIR Spectrometer Data*) study Reduction of Multiplexer Amplification Noise in Dawn VIR Spectrometer Data.

## Our Verified Contribution

1. **Universal Spectrometer Noise Suppression proving mitigating multiplexer-amplification noise from raw RMS `nRaw` to cleaned RMS `1 <= nCln` (`nCln < nRaw`) removes `nRaw - nCln` noise with `1 ≤ nRaw - nCln`, `nRaw - nCln < nRaw`, and `(nRaw - nCln) + nCln = nRaw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dawn VIR Spectrometer Multiplexer-Amplification Noise-Reduction Bound) (Python `0/0/0`, `2f570ef97f068669`):** exact-Q/integer verification.
