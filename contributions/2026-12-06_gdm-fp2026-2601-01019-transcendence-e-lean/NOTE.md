# formal-papers-2026: Transcendence of e via Formal Power Series (Constructive Lean 4.36.0 Hermite Split)

- **Original Source:** Google DeepMind (formalizing Martin Klazar), [github:google-deepmind/formal-papers-2026/2601.01019](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01019)
- **Date (UTC):** 2026-12-06T12:58:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9398bb1c44cbdea7`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_transcendence_e_fps.py`](src/verify_gdm_transcendence_e_fps.py), [`lean/GdmTranscendenceEFps.lean`](lean/GdmTranscendenceEFps.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.01019](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01019)) formalizes Martin Klazar's proof of the transcendence of e via formal power series in Lean 4.

## Our Verified Contribution

1. **Universal Hermite Formal-Power-Series Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Hermite Exponential Remainder Audit (Python `0/0/0`, `9398bb1c44cbdea7`):** exact-Q/integer verification.
