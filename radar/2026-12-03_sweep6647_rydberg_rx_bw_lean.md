# Sweep #6647 — Communication Bandwidth Limits of Rydberg-Atom Receivers: Constructive Lean 4 Universal Rydberg-Receiver Bandwidth Budget proving subtracting positive transit/decoherence overhead `1 <= ovh` (`ovh < ceil`) from atomic Rabi bandwidth ceiling `ceil` leaves usable bandwidth `ceil - ovh < ceil` satisfying `(ceil - ovh) + ovh = ceil`. (`arXiv:2611.41889`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Rajavardhan Talashila, Stone B. Oliver, Noah Schlossberger et al. ([arXiv:2611.41889](https://arxiv.org/abs/2611.41889))
- **Contribution:** `contributions/2026-12-04_rydberg-rx-bw-lean` (#6386)
- **Verification:** Python `0/0/0` (`d40da5c57af4d9c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Rydberg-Receiver Bandwidth Budget proving subtracting positive transit/decoherence overhead `1 <= ovh` (`ovh < ceil`) from atomic Rabi bandwidth ceiling `ceil` leaves usable bandwidth `ceil - ovh < ceil` satisfying `(ceil - ovh) + ovh = ceil`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Rydberg-Atom Receiver Decoherence-Limited Bandwidth Ceiling) (`0/0/0`):** exact arithmetic audit (`d40da5c57af4d9c7`).
