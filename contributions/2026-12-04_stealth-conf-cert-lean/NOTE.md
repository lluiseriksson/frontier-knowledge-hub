# Selective Confidentiality Certificates for Causal Public-Information Stealth Attacks: Constructive Lean 4 Universal state-confidentiality partition proving splitting total state coordinates `nTot` into protected (`nPriv`) and public (`nPub`) subsets (`nPriv + nPub = nTot`) uniquely determines `nPub = nTot - nPriv` with `nPriv <= nTot`

- **Original Paper:** Hyuntae Kim, [arXiv:2612.00588](https://arxiv.org/abs/2612.00588)
- **Date (UTC):** 2026-12-04T07:17:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1694408b2728f14a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stealth_conf_cert.py`](src/verify_stealth_conf_cert.py), [`lean/StealthConfCert.lean`](lean/StealthConfCert.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hyuntae Kim ([arXiv:2612.00588](https://arxiv.org/abs/2612.00588), *Selective Confidentiality Certificates for Causal Public-Information Stealth Attacks*) study Selective Confidentiality Certificates for Causal Public-Information Stealth Attacks.

## Our Verified Contribution

1. **Universal state-confidentiality partition proving splitting total state coordinates `nTot` into protected (`nPriv`) and public (`nPub`) subsets (`nPriv + nPub = nTot`) uniquely determines `nPub = nTot - nPriv` with `nPriv <= nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Selective Confidentiality-Certificate State-Partition Identity) (Python `0/0/0`, `1694408b2728f14a`):** exact-Q/integer verification.
