# Sweep #4204 — NegSep: Analyzing and Mitigating Background Shortcuts in Negative-Label Zero-Shot OOD Detection: Constructive Lean 4 Universal background-shortcut isolation proving excluding `1 <= bg` background-shortcut patches from total image patches `fg + bg` strictly isolates foreground semantic support (`fg < fg + bg` and `(fg + bg) - fg = bg`) (`arXiv:2612.01162`)

- **Date (UTC):** 2026-12-04T09:45:37Z
- **Original author(s):** Kahyeon Kim, Eunju Lee, Keunhyeung Park, Junehyoung Kwon, Yoonji Lee, Hayeong Ryu ([arXiv:2612.01162](https://arxiv.org/abs/2612.01162))
- **Contribution:** `contributions/2026-12-04_negsep-ood-fg-bg-lean` (#4104)
- **Verification:** Python `0/0/0` (`40eaf021ab4a8777`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal background-shortcut isolation proving excluding `1 <= bg` background-shortcut patches from total image patches `fg + bg` strictly isolates foreground semantic support (`fg < fg + bg` and `(fg + bg) - fg = bg`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (NegSep Foreground-vs-Background Zero-Shot OOD Patch Partition) (`0/0/0`):** exact arithmetic audit (`40eaf021ab4a8777`).
