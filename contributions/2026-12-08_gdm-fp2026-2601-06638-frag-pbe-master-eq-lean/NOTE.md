# formal-papers-2026: Conservative Log-Size Master Equation for Fragmentation PBEs (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Juan J. Segura), [github:google-deepmind/formal-papers-2026/2601.06638](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06638)
- **Date (UTC):** 2026-12-08T18:56:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fd741b6e543f0765`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_frag_pbe_master_eq.py`](src/verify_gdm_frag_pbe_master_eq.py), [`lean/GdmFragPbeMasterEq.lean`](lean/GdmFragPbeMasterEq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06638](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06638)) formalizes Juan J. Segura's conservative log-size master equation for fragmentation population balance equations in Lean 4.

## Our Verified Contribution

1. **Universal Population-Balance Mass-Conservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Fragmentation PBE Audit (Python `0/0/0`, `fd741b6e543f0765`):** exact-Q/integer verification.
