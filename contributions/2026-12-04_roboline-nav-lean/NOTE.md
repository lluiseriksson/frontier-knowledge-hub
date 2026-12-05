# RoboLINE: Learning Interaction-Aware Navigation from Egocentric Human Videos: Constructive Lean 4 Universal Social-Navigation Clearance Margin proving maintaining actual distance `dSafe + dBuf <= dAct` with positive comfort buffer `1 <= dBuf` guarantees strict collision-free separation `dSafe < dAct` and buffer headroom `dBuf <= dAct - dSafe`

- **Original Paper:** Mingfei Chen, Amrita Mazumdar, Elie Aljalbout, Alperen Degirmenci, Shengze Wang, Claudia D'Arpino, Christian Jacobsen, Yashraj Narang, Eli Shlizerman, Shalini De Mello, Koki Nagano, [arXiv:2612.06297](https://arxiv.org/abs/2612.06297)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`04eac233e84898a9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_roboline_nav.py`](src/verify_roboline_nav.py), [`lean/RobolineNav.lean`](lean/RobolineNav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingfei Chen, Amrita Mazumdar, Elie Aljalbout, Alperen Degirmenci, Shengze Wang, Claudia D'Arpino, Christian Jacobsen, Yashraj Narang, Eli Shlizerman, Shalini De Mello, Koki Nagano ([arXiv:2612.06297](https://arxiv.org/abs/2612.06297), *RoboLINE: Learning Interaction-Aware Navigation from Egocentric Human Videos*) study RoboLINE: Learning Interaction-Aware Navigation from Egocentric Human Videos.

## Our Verified Contribution

1. **Universal Social-Navigation Clearance Margin proving maintaining actual distance `dSafe + dBuf <= dAct` with positive comfort buffer `1 <= dBuf` guarantees strict collision-free separation `dSafe < dAct` and buffer headroom `dBuf <= dAct - dSafe` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RoboLINE Interaction-Aware Navigation Human-Clearance Safety Margin) (Python `0/0/0`, `04eac233e84898a9`):** exact-Q/integer verification.
