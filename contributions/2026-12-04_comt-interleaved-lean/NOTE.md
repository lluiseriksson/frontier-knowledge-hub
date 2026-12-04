# Chain-of-Multimodal-Thought: Interleaved Textual and Latent Visual Reasoning: Constructive Lean 4 Universal Interleaved Reasoning Budget Bound proving interleaved textual steps `nTxt` and latent visual steps `nLat` with `nTxt + nLat = nTot <= nMax` enforce `nTxt <= nMax ∧ nMax - nTot + nTxt + nLat = nMax`

- **Original Paper:** Bomin Wei, Junwei Yu, Yiming Qin, Konstantinos Kallidromitis, Jiaxin Ge, Trevor Darrell, XuDong Wang, [arXiv:2612.04778](https://arxiv.org/abs/2612.04778)
- **Date (UTC):** 2026-12-04T18:59:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e317ef41e246bd57`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_comt_interleaved.py`](src/verify_comt_interleaved.py), [`lean/ComtInterleaved.lean`](lean/ComtInterleaved.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Bomin Wei, Junwei Yu, Yiming Qin, Konstantinos Kallidromitis, Jiaxin Ge, Trevor Darrell, XuDong Wang ([arXiv:2612.04778](https://arxiv.org/abs/2612.04778), *Chain-of-Multimodal-Thought: Interleaved Textual and Latent Visual Reasoning*) study Chain-of-Multimodal-Thought: Interleaved Textual and Latent Visual Reasoning.

## Our Verified Contribution

1. **Universal Interleaved Reasoning Budget Bound proving interleaved textual steps `nTxt` and latent visual steps `nLat` with `nTxt + nLat = nTot <= nMax` enforce `nTxt <= nMax ∧ nMax - nTot + nTxt + nLat = nMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Chain-of-Multimodal-Thought Interleaved Text-Latent Budget Conservation) (Python `0/0/0`, `e317ef41e246bd57`):** exact-Q/integer verification.
