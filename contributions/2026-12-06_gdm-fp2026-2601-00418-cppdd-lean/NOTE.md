# formal-papers-2026: CPPDD Consensus Privacy-Preserving Data Sharing (Constructive Lean 4.36.0 Quorum Split)

- **Original Source:** Google DeepMind (formalizing Panth-Malla), [github:google-deepmind/formal-papers-2026/2601.00418](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00418)
- **Date (UTC):** 2026-12-06T10:50:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5e62f4e99f4420ed`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_cppdd_datasharing.py`](src/verify_gdm_cppdd_datasharing.py), [`lean/GdmCppddDatasharing.lean`](lean/GdmCppddDatasharing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00418](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00418)) formalizes Prajwal Panth and Sahaj Raj Malla's CPPDD consensus multi-client data sharing protocol in Lean 4.

## Our Verified Contribution

1. **Universal BFT Share-Quorum Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Consensus Share-Quorum Audit (Python `0/0/0`, `5e62f4e99f4420ed`):** exact-Q/integer verification.
