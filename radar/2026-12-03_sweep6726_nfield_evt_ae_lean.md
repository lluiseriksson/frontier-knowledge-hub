# Sweep #6726 — Learning physical event representations by incorporating neural fields into autoencoders: Constructive Lean 4 Universal Event-Encoder Dimension Reduction proving compressing raw detector hit dimensionality `dIn` to latent neural-field code `1 <= dLat` (`dLat < dIn`) removes `dIn - dLat` redundant coordinates with `1 ≤ dIn - dLat`, `dIn - dLat < dIn`, and `(dIn - dLat) + dLat = dIn`. (`arXiv:2611.40690`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** R. Fitagdinov, I. Kharuk ([arXiv:2611.40690](https://arxiv.org/abs/2611.40690))
- **Contribution:** `contributions/2026-12-04_nfield-evt-ae-lean` (#6465)
- **Verification:** Python `0/0/0` (`8037435579f375b3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Event-Encoder Dimension Reduction proving compressing raw detector hit dimensionality `dIn` to latent neural-field code `1 <= dLat` (`dLat < dIn`) removes `dIn - dLat` redundant coordinates with `1 ≤ dIn - dLat`, `dIn - dLat < dIn`, and `(dIn - dLat) + dLat = dIn`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Neural-Field Physics-Event Autoencoder Bottleneck Compression Identity) (`0/0/0`):** exact arithmetic audit (`8037435579f375b3`).
