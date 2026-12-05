# Sweep #7070 — Reduction of Multiplexer Amplification Noise in Dawn VIR Spectrometer Data: Constructive Lean 4 Universal Spectrometer Noise Suppression proving mitigating multiplexer-amplification noise from raw RMS `nRaw` to cleaned RMS `1 <= nCln` (`nCln < nRaw`) removes `nRaw - nCln` noise with `1 ≤ nRaw - nCln`, `nRaw - nCln < nRaw`, and `(nRaw - nCln) + nCln = nRaw`. (`arXiv:2611.38406`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** George D McDonald, Kieran Brown, Bryn King et al. ([arXiv:2611.38406](https://arxiv.org/abs/2611.38406))
- **Contribution:** `contributions/2026-12-04_dawn-vir-mux-lean` (#6808)
- **Verification:** Python `0/0/0` (`2f570ef97f068669`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Spectrometer Noise Suppression proving mitigating multiplexer-amplification noise from raw RMS `nRaw` to cleaned RMS `1 <= nCln` (`nCln < nRaw`) removes `nRaw - nCln` noise with `1 ≤ nRaw - nCln`, `nRaw - nCln < nRaw`, and `(nRaw - nCln) + nCln = nRaw`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Dawn VIR Spectrometer Multiplexer-Amplification Noise-Reduction Bound) (`0/0/0`):** exact arithmetic audit (`2f570ef97f068669`).
