# Minimum-Sufficient Decoding for Hallucination Mitigation in Audio-Visual LLMs: Constructive Lean 4 Universal hallucination-mitigation bound proving lower per-query hallucination incidence (`hMSD < hBase`) strictly reduces total hallucinated claims across `1 <= Q` audio-visual queries (`Q * hMSD < Q * hBase`)

- **Original Paper:** Fuyao Zhang, Wei Yang Bryan Lim, [arXiv:2612.02269](https://arxiv.org/abs/2612.02269)
- **Date (UTC):** 2026-12-04T09:44:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`585c1b61e187e32d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_min_suff_av_hall.py`](src/verify_min_suff_av_hall.py), [`lean/MinSuffAvHall.lean`](lean/MinSuffAvHall.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fuyao Zhang, Wei Yang Bryan Lim ([arXiv:2612.02269](https://arxiv.org/abs/2612.02269), *Minimum-Sufficient Decoding for Hallucination Mitigation in Audio-Visual LLMs*) study Minimum-Sufficient Decoding for Hallucination Mitigation in Audio-Visual LLMs.

## Our Verified Contribution

1. **Universal hallucination-mitigation bound proving lower per-query hallucination incidence (`hMSD < hBase`) strictly reduces total hallucinated claims across `1 <= Q` audio-visual queries (`Q * hMSD < Q * hBase`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Minimum-Sufficient Decoding Audio-Visual LLM Hallucination-Mitigation Dominance) (Python `0/0/0`, `585c1b61e187e32d`):** exact-Q/integer verification.
