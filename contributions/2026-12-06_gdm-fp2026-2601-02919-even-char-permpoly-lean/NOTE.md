# formal-papers-2026: Even-Char Permutation Polynomial Inverses (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Singh-Kumar-Prakash), [github:google-deepmind/formal-papers-2026/2601.02919](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02919)
- **Date (UTC):** 2026-12-07T08:20:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e93cedbb4a1cb35`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_even_char_permpoly.py`](src/verify_gdm_even_char_permpoly.py), [`lean/GdmEvenCharPermpoly.lean`](lean/GdmEvenCharPermpoly.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.02919](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02919)) formalizes Singh, Kumar, and Prakash's inverses of six trace permutation polynomial classes in Lean 4.

## Our Verified Contribution

1. **Universal Trace-Subfield Bijection Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Even-Char Permutation Inverse Audit (Python `0/0/0`, `9e93cedbb4a1cb35`):** exact-Q/integer verification.
