# Sweep #7093 — Optimal subbanding to model frequency-dependent pulse profile evolution in narrowband pulsar timing: Constructive Lean 4 Universal Pulsar-Subband Compression proving collapsing `nCh` raw filterbank channels into `1 <= nSub` optimal timing subbands (`nSub < nCh`) removes `nCh - nSub` redundant TOA streams with `1 ≤ nCh - nSub`, `nCh - nSub < nCh`, and `(nCh - nSub) + nSub = nCh`. (`arXiv:2611.38166`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Pratik Tarafdar, Debabrata Deb, Shaswata Chowdhury et al. ([arXiv:2611.38166](https://arxiv.org/abs/2611.38166))
- **Contribution:** `contributions/2026-12-04_psr-opt-subb-lean` (#6831)
- **Verification:** Python `0/0/0` (`4e80cde1eb16a5e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Pulsar-Subband Compression proving collapsing `nCh` raw filterbank channels into `1 <= nSub` optimal timing subbands (`nSub < nCh`) removes `nCh - nSub` redundant TOA streams with `1 ≤ nCh - nSub`, `nCh - nSub < nCh`, and `(nCh - nSub) + nSub = nCh`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Narrowband Pulsar-Timing Optimal Frequency-Subband Reduction Conservation) (`0/0/0`):** exact arithmetic audit (`4e80cde1eb16a5e9`).
