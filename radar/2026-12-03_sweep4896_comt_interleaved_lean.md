# Sweep #4896 — Chain-of-Multimodal-Thought: Interleaved Textual and Latent Visual Reasoning: Constructive Lean 4 Universal Interleaved Reasoning Budget Bound proving interleaved textual steps `nTxt` and latent visual steps `nLat` with `nTxt + nLat = nTot <= nMax` enforce `nTxt <= nMax ∧ nMax - nTot + nTxt + nLat = nMax` (`arXiv:2612.04778`)

- **Date (UTC):** 2026-12-04T18:59:09Z
- **Original author(s):** Bomin Wei, Junwei Yu, Yiming Qin, Konstantinos Kallidromitis, Jiaxin Ge, Trevor Darrell, XuDong Wang ([arXiv:2612.04778](https://arxiv.org/abs/2612.04778))
- **Contribution:** `contributions/2026-12-04_comt-interleaved-lean` (#4750)
- **Verification:** Python `0/0/0` (`e317ef41e246bd57`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Interleaved Reasoning Budget Bound proving interleaved textual steps `nTxt` and latent visual steps `nLat` with `nTxt + nLat = nTot <= nMax` enforce `nTxt <= nMax ∧ nMax - nTot + nTxt + nLat = nMax` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Chain-of-Multimodal-Thought Interleaved Text-Latent Budget Conservation) (`0/0/0`):** exact arithmetic audit (`e317ef41e246bd57`).
