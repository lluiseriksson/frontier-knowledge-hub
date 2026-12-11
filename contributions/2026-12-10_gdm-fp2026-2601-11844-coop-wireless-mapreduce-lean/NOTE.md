# formal-papers-2026: Necessity of Cooperative Transmissions for Wireless MapReduce (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bi-Wigger), [github:google-deepmind/formal-papers-2026/2601.11844](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11844)
- **Date (UTC):** 2026-12-11T04:41:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dfd7853faeb6cf17`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_coop_wireless_mapreduce.py`](src/verify_gdm_coop_wireless_mapreduce.py), [`lean/GdmCoopWirelessMapreduce.lean`](lean/GdmCoopWirelessMapreduce.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.11844](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11844)) formalizes Bi and Wigger's cooperative-transmission necessity theorem for wireless MapReduce shuffle channels in Lean 4.

## Our Verified Contribution

1. **Universal Coded-Multicast Shuffle Load Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Wireless MapReduce Audit (Python `0/0/0`, `dfd7853faeb6cf17`):** exact rational/integer audit.
