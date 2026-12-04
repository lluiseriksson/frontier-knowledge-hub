# RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents: Constructive Lean 4 Universal puzzle-progression invariant proving unlocked plus remaining verifiable sub-locks (`kOpen + kLock = kTot`) bounds unlocked count (`kOpen <= kTot`) and uniquely fixes remaining stages (`kLock = kTot - kOpen`)

- **Original Paper:** Kaining Ying, Lihong Lin, Haonan Han, Zhiquan Wu, Junyan He, Chen Xin, [arXiv:2612.02012](https://arxiv.org/abs/2612.02012)
- **Date (UTC):** 2026-12-04T09:44:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b61a534d0348e63c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_roboescape_verif.py`](src/verify_roboescape_verif.py), [`lean/RoboescapeVerif.lean`](lean/RoboescapeVerif.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaining Ying, Lihong Lin, Haonan Han, Zhiquan Wu, Junyan He, Chen Xin ([arXiv:2612.02012](https://arxiv.org/abs/2612.02012), *RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents*) study RoboEscape: Generating Verifiable Escape Rooms for Long-Horizon Robot-Use Agents.

## Our Verified Contribution

1. **Universal puzzle-progression invariant proving unlocked plus remaining verifiable sub-locks (`kOpen + kLock = kTot`) bounds unlocked count (`kOpen <= kTot`) and uniquely fixes remaining stages (`kLock = kTot - kOpen`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RoboEscape Verifiable Escape-Room Lock-Progression Conservation) (Python `0/0/0`, `b61a534d0348e63c`):** exact-Q/integer verification.
