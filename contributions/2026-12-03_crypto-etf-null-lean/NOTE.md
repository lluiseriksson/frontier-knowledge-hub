# Options Flow in Spot Crypto ETFs Does Not Predict the Weekend: A Pre-Specified Null, a Contrarian Lead, and a Frozen Forward Test: Constructive Lean 4 Universal pre-specified null criterion proving the signed weekend excess return `rFlow - rBase` on `Int` vanishes IFF options flow delivers zero predictive edge over baseline (`rFlow = rBase`)

- **Original Paper:** Henry Zhang, [arXiv:2612.02319](https://arxiv.org/abs/2612.02319)
- **Date (UTC):** 2026-12-04T07:16:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`66975545478bc127`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crypto_etf_null.py`](src/verify_crypto_etf_null.py), [`lean/CryptoEtfNull.lean`](lean/CryptoEtfNull.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Henry Zhang ([arXiv:2612.02319](https://arxiv.org/abs/2612.02319), *Options Flow in Spot Crypto ETFs Does Not Predict the Weekend: A Pre-Specified Null, a Contrarian Lead, and a Frozen Forward Test*) study Options Flow in Spot Crypto ETFs Does Not Predict the Weekend: A Pre-Specified Null, a Contrarian Lead, and a Frozen Forward Test.

## Our Verified Contribution

1. **Universal pre-specified null criterion proving the signed weekend excess return `rFlow - rBase` on `Int` vanishes IFF options flow delivers zero predictive edge over baseline (`rFlow = rBase`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spot-Crypto-ETF Weekend Options-Flow Zero-Edge Null Equivalence) (Python `0/0/0`, `66975545478bc127`):** exact-Q/integer verification.
