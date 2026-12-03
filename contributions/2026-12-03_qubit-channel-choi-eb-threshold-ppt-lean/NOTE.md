# Entanglement Cost of Simulating Qubit Channels: Constructive Lean 4 Universal Depolarizing-Channel Choi CPTP & PPT Entanglement-Breaking Threshold p >= 2/3, Central-Block Determinant & Zero-Axiom [] Sign-Flip Kernel

- **Original Paper:** Kun Fang, [arXiv:2612.03467](https://arxiv.org/abs/2612.03467)
- **Date (UTC):** 2026-12-03T11:43:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`84309c1cc3975df2`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_qubit_channel_choi_eb_threshold.py`](src/verify_qubit_channel_choi_eb_threshold.py), [`lean/QubitChannelChoiEBThreshold.lean`](lean/QubitChannelChoiEBThreshold.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kun Fang ([arXiv:2612.03467](https://arxiv.org/abs/2612.03467), *Entanglement cost of simulating qubit channels*) characterizes the entanglement cost required to simulate noisy qubit quantum channels.

## Our Verified Contribution

1. **Universal Depolarizing-Channel Choi Trace-1, CPTP Partial-Trace & Exact Peres-Horodecki PPT/Entanglement-Breaking Threshold `p >= 2/3`, Universal Partial-Transpose 2x2 Determinant Factorization & Zero-Axiom `[]` Sign-Flip Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `0 <= 3a - 2D <-> 2D <= 3a` and `det = (3a - 2D)(2D - a)`.
2. **13-Point Depolarizing Choi/PPT Spectrum, CPTP Partial Trace & Dephasing `q = 1/2` EB Audit (Python `0/0/0`):** certifies exact Werner-Choi eigenvalues and entanglement-breaking threshold.
