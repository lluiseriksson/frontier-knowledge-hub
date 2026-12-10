# formal-papers-2026: Achievable Degrees of Freedom in Massive MIMO via Characteristic Modes (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Yue-Miao-Zeng-Lin), [github:google-deepmind/formal-papers-2026/2601.10576](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10576)
- **Date (UTC):** 2026-12-10T10:13:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5dcfe95d60a818c7`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_mimo_characteristic_mode.py`](src/verify_gdm_mimo_characteristic_mode.py), [`lean/GdmMimoCharacteristicMode.lean`](lean/GdmMimoCharacteristicMode.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.10576](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10576)) formalizes Yue, Miao, Zeng, and Lin's massive MIMO degrees-of-freedom analysis via characteristic modes in Lean 4.

## Our Verified Contribution

1. **Universal Electromagnetic Modal-Rank Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Massive MIMO DoF Audit (Python `0/0/0`, `5dcfe95d60a818c7`):** exact rational/integer audit.
