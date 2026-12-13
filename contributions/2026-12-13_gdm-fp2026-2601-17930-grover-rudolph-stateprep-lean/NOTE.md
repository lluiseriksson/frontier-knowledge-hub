# formal-papers-2026: Rigorous Proof of Grover-Rudolph State Preparation (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Falco-Falco-Pomares-Matthies), [github:google-deepmind/formal-papers-2026/2601.17930](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17930)
- **Date (UTC):** 2026-12-13T23:53:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fa9a74233b5b5199`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_grover_rudolph_stateprep.py`](src/verify_gdm_grover_rudolph_stateprep.py), [`lean/GdmGroverRudolphStateprep.lean`](lean/GdmGroverRudolphStateprep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.17930](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17930)) formalizes Falco, Falco-Pomares, and Matthies's rigorous proof of the Grover-Rudolph state preparation algorithm in Lean 4.

## Our Verified Contribution

1. **Universal Dyadic-Rotation Amplitude Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Grover-Rudolph State-Prep Audit (Python `0/0/0`, `fa9a74233b5b5199`):** exact rational/integer audit.
