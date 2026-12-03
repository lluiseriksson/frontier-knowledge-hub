# Deterministic Gossiping and Sparse Reporting in Directed Radio Networks: Constructive Lean 4 Universal Sparse-vs-Dense Exponent Separation (n^18 < n^20) & Key-Reporting Ceiling

- **Original Paper:** Qin Xin, [arXiv:2612.02355](https://arxiv.org/abs/2612.02355)
- **Date (UTC):** 2026-12-03T17:03:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0a426c7fced20aac`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_radio_gossip_exp.py`](src/verify_radio_gossip_exp.py), [`lean/RadioGossipExp.lean`](lean/RadioGossipExp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qin Xin ([arXiv:2612.02355](https://arxiv.org/abs/2612.02355), *Deterministic Gossiping and Sparse Reporting in Directed Radio Networks*) bound deterministic radio gossiping rounds by O~(min(n^(4/3), (n*m)^(3/5))) (n^(6/5) in sparse networks) and key reporting by O~(n*sqrt(k)).

## Our Verified Contribution

1. **Universal Sparse-vs-Dense Exponent Separation (n^18 < n^20) & Key-Reporting Ceiling (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Complexity Progression 6/5 < 4/3 < 3/2 Audit (Python `0/0/0`, `0a426c7fced20aac`):** exact-Q/integer verification.
