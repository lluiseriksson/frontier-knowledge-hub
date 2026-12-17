# formal-papers-2026: Traffic Flow Reconstruction from Limited Collected Data (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Baloul-Hayat-Liard-Lissy), [github:google-deepmind/formal-papers-2026/2602.11336](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.11336)
- **Date (UTC):** 2026-12-17T21:55:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f97e5598e9bf9a65`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_traffic_flow_recon.py`](src/verify_gdm_traffic_flow_recon.py), [`lean/GdmTrafficFlowRecon.lean`](lean/GdmTrafficFlowRecon.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.11336](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.11336)) formalizes Baloul, Hayat, Liard, and Lissy's traffic flow reconstruction from limited collected data in Lean 4.

## Our Verified Contribution

1. **Universal Conservation-Law Observability Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Traffic Flow Reconstruction Audit (Python `0/0/0`, `f97e5598e9bf9a65`):** exact rational/integer audit.
