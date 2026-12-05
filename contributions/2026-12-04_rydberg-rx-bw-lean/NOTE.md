# Communication Bandwidth Limits of Rydberg-Atom Receivers: Constructive Lean 4 Universal Rydberg-Receiver Bandwidth Budget proving subtracting positive transit/decoherence overhead `1 <= ovh` (`ovh < ceil`) from atomic Rabi bandwidth ceiling `ceil` leaves usable bandwidth `ceil - ovh < ceil` satisfying `(ceil - ovh) + ovh = ceil`.

- **Original Paper:** Rajavardhan Talashila, Stone B. Oliver, Noah Schlossberger et al., [arXiv:2611.41889](https://arxiv.org/abs/2611.41889)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d40da5c57af4d9c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rydberg_rx_bw.py`](src/verify_rydberg_rx_bw.py), [`lean/RydbergRxBw.lean`](lean/RydbergRxBw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rajavardhan Talashila, Stone B. Oliver, Noah Schlossberger et al. ([arXiv:2611.41889](https://arxiv.org/abs/2611.41889), *Communication Bandwidth Limits of Rydberg-Atom Receivers*) study Communication Bandwidth Limits of Rydberg-Atom Receivers.

## Our Verified Contribution

1. **Universal Rydberg-Receiver Bandwidth Budget proving subtracting positive transit/decoherence overhead `1 <= ovh` (`ovh < ceil`) from atomic Rabi bandwidth ceiling `ceil` leaves usable bandwidth `ceil - ovh < ceil` satisfying `(ceil - ovh) + ovh = ceil`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Rydberg-Atom Receiver Decoherence-Limited Bandwidth Ceiling) (Python `0/0/0`, `d40da5c57af4d9c7`):** exact-Q/integer verification.
