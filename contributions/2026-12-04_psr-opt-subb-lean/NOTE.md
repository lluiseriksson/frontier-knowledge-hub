# Optimal subbanding to model frequency-dependent pulse profile evolution in narrowband pulsar timing: Constructive Lean 4 Universal Pulsar-Subband Compression proving collapsing `nCh` raw filterbank channels into `1 <= nSub` optimal timing subbands (`nSub < nCh`) removes `nCh - nSub` redundant TOA streams with `1 ≤ nCh - nSub`, `nCh - nSub < nCh`, and `(nCh - nSub) + nSub = nCh`.

- **Original Paper:** Pratik Tarafdar, Debabrata Deb, Shaswata Chowdhury et al., [arXiv:2611.38166](https://arxiv.org/abs/2611.38166)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e80cde1eb16a5e9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_psr_opt_subb.py`](src/verify_psr_opt_subb.py), [`lean/PsrOptSubb.lean`](lean/PsrOptSubb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pratik Tarafdar, Debabrata Deb, Shaswata Chowdhury et al. ([arXiv:2611.38166](https://arxiv.org/abs/2611.38166), *Optimal subbanding to model frequency-dependent pulse profile evolution in narrowband pulsar timing*) study Optimal subbanding to model frequency-dependent pulse profile evolution in narrowband pulsar timing.

## Our Verified Contribution

1. **Universal Pulsar-Subband Compression proving collapsing `nCh` raw filterbank channels into `1 <= nSub` optimal timing subbands (`nSub < nCh`) removes `nCh - nSub` redundant TOA streams with `1 ≤ nCh - nSub`, `nCh - nSub < nCh`, and `(nCh - nSub) + nSub = nCh`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Narrowband Pulsar-Timing Optimal Frequency-Subband Reduction Conservation) (Python `0/0/0`, `4e80cde1eb16a5e9`):** exact-Q/integer verification.
