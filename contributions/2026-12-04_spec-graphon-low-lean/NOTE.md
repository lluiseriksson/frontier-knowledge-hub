# Low Frequencies Are the Key: Spectral Graphon Estimation: Constructive Lean 4 Universal Spectral Cutoff Monotonicity proving absorbing `1 <= d <= eHigh` additional low-frequency spectral energy strictly lowers high-frequency truncation residual `(eLow + eHigh) - (eLow + d) < eHigh` while preserving total Parseval energy

- **Original Paper:** Mahalakshmi Sabanayagam, Suk Yee Yong, Asiri Wijesinghe, Cheng Soon Ong, Sevvandi Kandanaarachchi, [arXiv:2612.04772](https://arxiv.org/abs/2612.04772)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bfc1f26473dd27ca`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spec_graphon_low.py`](src/verify_spec_graphon_low.py), [`lean/SpecGraphonLow.lean`](lean/SpecGraphonLow.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mahalakshmi Sabanayagam, Suk Yee Yong, Asiri Wijesinghe, Cheng Soon Ong, Sevvandi Kandanaarachchi ([arXiv:2612.04772](https://arxiv.org/abs/2612.04772), *Low Frequencies Are the Key: Spectral Graphon Estimation*) study Low Frequencies Are the Key: Spectral Graphon Estimation.

## Our Verified Contribution

1. **Universal Spectral Cutoff Monotonicity proving absorbing `1 <= d <= eHigh` additional low-frequency spectral energy strictly lowers high-frequency truncation residual `(eLow + eHigh) - (eLow + d) < eHigh` while preserving total Parseval energy (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spectral Graphon Low-Frequency Energy-Truncation Law) (Python `0/0/0`, `bfc1f26473dd27ca`):** exact-Q/integer verification.
