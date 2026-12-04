# MIMO-OTFS Channel Estimation as a Frequency Estimation Problem: A Pilot Design with 2D Cyclic Prefix: Constructive Lean 4 Universal 2D-CP resource identity proving appending delay (`cpd`) and Doppler (`cpt`) cyclic prefixes expands an `M x N` OTFS frame to `M * N + M * cpt + cpd * N + cpd * cpt`

- **Original Paper:** Omid Aghda, Michal Szczachor, Dariusz Kania, Robin Shrestha, Mohd Adnan, João Guerreiro, [arXiv:2612.02153](https://arxiv.org/abs/2612.02153)
- **Date (UTC):** 2026-12-04T07:16:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`44c9deb0562d481d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mimo_otfs_2dcp.py`](src/verify_mimo_otfs_2dcp.py), [`lean/MimoOtfs2dcp.lean`](lean/MimoOtfs2dcp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Omid Aghda, Michal Szczachor, Dariusz Kania, Robin Shrestha, Mohd Adnan, João Guerreiro ([arXiv:2612.02153](https://arxiv.org/abs/2612.02153), *MIMO-OTFS Channel Estimation as a Frequency Estimation Problem: A Pilot Design with 2D Cyclic Prefix*) study MIMO-OTFS Channel Estimation as a Frequency Estimation Problem: A Pilot Design with 2D Cyclic Prefix.

## Our Verified Contribution

1. **Universal 2D-CP resource identity proving appending delay (`cpd`) and Doppler (`cpt`) cyclic prefixes expands an `M x N` OTFS frame to `M * N + M * cpt + cpd * N + cpd * cpt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MIMO-OTFS Two-Dimensional Cyclic-Prefix Delay-Doppler Grid Expansion Identity) (Python `0/0/0`, `44c9deb0562d481d`):** exact-Q/integer verification.
