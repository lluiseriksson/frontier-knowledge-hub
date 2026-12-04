# Test-Time Backdoor Detection for GUI Agents by Visual Evidence Persistence: Constructive Lean 4 Universal Visual-Persistence Verification Bound proving that when persistent benign frames `nPers` plus transient trigger frames `nTrans` equal `nTot` and `nThresh <= nPers`, transient frames are strictly capped by `nTrans <= nTot - nThresh`

- **Original Paper:** Zhifang Zhang, Weitong Chen, Olaf Maennel, Wei Emma Zhang, Hao Chen, Lei Feng, Miao Xu, [arXiv:2612.05190](https://arxiv.org/abs/2612.05190)
- **Date (UTC):** 2026-12-04T19:00:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6d68c6dca08a7fc9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gui_backdoor_ev.py`](src/verify_gui_backdoor_ev.py), [`lean/GuiBackdoorEv.lean`](lean/GuiBackdoorEv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhifang Zhang, Weitong Chen, Olaf Maennel, Wei Emma Zhang, Hao Chen, Lei Feng, Miao Xu ([arXiv:2612.05190](https://arxiv.org/abs/2612.05190), *Test-Time Backdoor Detection for GUI Agents by Visual Evidence Persistence*) study Test-Time Backdoor Detection for GUI Agents by Visual Evidence Persistence.

## Our Verified Contribution

1. **Universal Visual-Persistence Verification Bound proving that when persistent benign frames `nPers` plus transient trigger frames `nTrans` equal `nTot` and `nThresh <= nPers`, transient frames are strictly capped by `nTrans <= nTot - nThresh` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GUI-Agent Test-Time Backdoor Detection Visual-Evidence Persistence Bound) (Python `0/0/0`, `6d68c6dca08a7fc9`):** exact-Q/integer verification.
