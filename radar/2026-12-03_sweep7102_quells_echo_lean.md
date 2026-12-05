# Sweep #7102 — QUELLS: Detecting Strong-Lensing Echoes in Unresolved Quasar Light Curves: Constructive Lean 4 Universal Autocorrelation-Lag Overlap proving a lensing time-delay lag `1 <= dt` strictly shorter than monitoring baseline `tBase` (`dt < tBase`) leaves `tBase - dt` overlapping echo epochs with `1 ≤ tBase - dt`, `tBase - dt < tBase`, and `(tBase - dt) + dt = tBase`. (`arXiv:2611.38153`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Júlia Laguna-Miralles, Vasily Belokurov, Miles Cranmer et al. ([arXiv:2611.38153](https://arxiv.org/abs/2611.38153))
- **Contribution:** `contributions/2026-12-04_quells-echo-lean` (#6840)
- **Verification:** Python `0/0/0` (`d0c83160fe4e4f7d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Autocorrelation-Lag Overlap proving a lensing time-delay lag `1 <= dt` strictly shorter than monitoring baseline `tBase` (`dt < tBase`) leaves `tBase - dt` overlapping echo epochs with `1 ≤ tBase - dt`, `tBase - dt < tBase`, and `(tBase - dt) + dt = tBase`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (QUELLS Unresolved-Quasar Strong-Lensing Time-Delay Echo Overlap Conservation) (`0/0/0`):** exact arithmetic audit (`d0c83160fe4e4f7d`).
