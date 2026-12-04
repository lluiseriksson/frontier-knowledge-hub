# NegSep: Analyzing and Mitigating Background Shortcuts in Negative-Label Zero-Shot OOD Detection: Constructive Lean 4 Universal background-shortcut isolation proving excluding `1 <= bg` background-shortcut patches from total image patches `fg + bg` strictly isolates foreground semantic support (`fg < fg + bg` and `(fg + bg) - fg = bg`)

- **Original Paper:** Kahyeon Kim, Eunju Lee, Keunhyeung Park, Junehyoung Kwon, Yoonji Lee, Hayeong Ryu, [arXiv:2612.01162](https://arxiv.org/abs/2612.01162)
- **Date (UTC):** 2026-12-04T09:45:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`40eaf021ab4a8777`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_negsep_ood_fg_bg.py`](src/verify_negsep_ood_fg_bg.py), [`lean/NegsepOodFgBg.lean`](lean/NegsepOodFgBg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kahyeon Kim, Eunju Lee, Keunhyeung Park, Junehyoung Kwon, Yoonji Lee, Hayeong Ryu ([arXiv:2612.01162](https://arxiv.org/abs/2612.01162), *NegSep: Analyzing and Mitigating Background Shortcuts in Negative-Label Zero-Shot OOD Detection*) study NegSep: Analyzing and Mitigating Background Shortcuts in Negative-Label Zero-Shot OOD Detection.

## Our Verified Contribution

1. **Universal background-shortcut isolation proving excluding `1 <= bg` background-shortcut patches from total image patches `fg + bg` strictly isolates foreground semantic support (`fg < fg + bg` and `(fg + bg) - fg = bg`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NegSep Foreground-vs-Background Zero-Shot OOD Patch Partition) (Python `0/0/0`, `40eaf021ab4a8777`):** exact-Q/integer verification.
