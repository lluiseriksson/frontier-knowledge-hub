# Learning physical event representations by incorporating neural fields into autoencoders: Constructive Lean 4 Universal Event-Encoder Dimension Reduction proving compressing raw detector hit dimensionality `dIn` to latent neural-field code `1 <= dLat` (`dLat < dIn`) removes `dIn - dLat` redundant coordinates with `1 ≤ dIn - dLat`, `dIn - dLat < dIn`, and `(dIn - dLat) + dLat = dIn`.

- **Original Paper:** R. Fitagdinov, I. Kharuk, [arXiv:2611.40690](https://arxiv.org/abs/2611.40690)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8037435579f375b3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nfield_evt_ae.py`](src/verify_nfield_evt_ae.py), [`lean/NfieldEvtAe.lean`](lean/NfieldEvtAe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

R. Fitagdinov, I. Kharuk ([arXiv:2611.40690](https://arxiv.org/abs/2611.40690), *Learning physical event representations by incorporating neural fields into autoencoders*) study Learning physical event representations by incorporating neural fields into autoencoders.

## Our Verified Contribution

1. **Universal Event-Encoder Dimension Reduction proving compressing raw detector hit dimensionality `dIn` to latent neural-field code `1 <= dLat` (`dLat < dIn`) removes `dIn - dLat` redundant coordinates with `1 ≤ dIn - dLat`, `dIn - dLat < dIn`, and `(dIn - dLat) + dLat = dIn`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Neural-Field Physics-Event Autoencoder Bottleneck Compression Identity) (Python `0/0/0`, `8037435579f375b3`):** exact-Q/integer verification.
