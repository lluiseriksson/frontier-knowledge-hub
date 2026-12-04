# Exploiting Cross-Modal Coherence Shortcuts: Adversarial Attacks on Audio-Visual Deepfake Detection: Constructive Lean 4 Universal shortcut-evasion criterion proving if a cross-modal adversarial perturbation drops detector score by `delta` exceeding the clean margin above threshold (`sClean < tau + delta`), then the perturbed score falls strictly below detection threshold (`sClean - delta < tau`)

- **Original Paper:** Jiawei Liang, Xinle Wang, Xianghao Jiao, Xiaochun Cao, [arXiv:2612.01865](https://arxiv.org/abs/2612.01865)
- **Date (UTC):** 2026-12-04T09:44:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`511540c99db202e7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_av_deepfake_shortcut.py`](src/verify_av_deepfake_shortcut.py), [`lean/AvDeepfakeShortcut.lean`](lean/AvDeepfakeShortcut.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiawei Liang, Xinle Wang, Xianghao Jiao, Xiaochun Cao ([arXiv:2612.01865](https://arxiv.org/abs/2612.01865), *Exploiting Cross-Modal Coherence Shortcuts: Adversarial Attacks on Audio-Visual Deepfake Detection*) study Exploiting Cross-Modal Coherence Shortcuts: Adversarial Attacks on Audio-Visual Deepfake Detection.

## Our Verified Contribution

1. **Universal shortcut-evasion criterion proving if a cross-modal adversarial perturbation drops detector score by `delta` exceeding the clean margin above threshold (`sClean < tau + delta`), then the perturbed score falls strictly below detection threshold (`sClean - delta < tau`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Audio-Visual Deepfake Cross-Modal Shortcut Evasion Margin) (Python `0/0/0`, `511540c99db202e7`):** exact-Q/integer verification.
