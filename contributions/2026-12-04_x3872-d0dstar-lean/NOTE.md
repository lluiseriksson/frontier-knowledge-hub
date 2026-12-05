# Determining Whether $X(3872)$ Lies Above or Below the $D^0\bar D^{*0}$ Threshold: Constructive Lean 4 Universal Threshold Detuning Identity proving resonance mass `mX` and open-charm threshold `mTh` satisfy `min mX mTh + Int.natAbs ((mX : Int) - (mTh : Int)) = max mX mTh`, lying identically at threshold iff `mX = mTh`.

- **Original Paper:** Yin Huang, Xurong Chen, [arXiv:2612.04973](https://arxiv.org/abs/2612.04973)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`77ce6dae9b21c46c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_x3872_d0dstar.py`](src/verify_x3872_d0dstar.py), [`lean/X3872D0dstar.lean`](lean/X3872D0dstar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yin Huang, Xurong Chen ([arXiv:2612.04973](https://arxiv.org/abs/2612.04973), *Determining Whether $X(3872)$ Lies Above or Below the $D^0\bar D^{*0}$ Threshold*) study Determining Whether $X(3872)$ Lies Above or Below the $D^0\bar D^{*0}$ Threshold.

## Our Verified Contribution

1. **Universal Threshold Detuning Identity proving resonance mass `mX` and open-charm threshold `mTh` satisfy `min mX mTh + Int.natAbs ((mX : Int) - (mTh : Int)) = max mX mTh`, lying identically at threshold iff `mX = mTh`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (X(3872) Mass vs D0-Dbar*0 Open-Charm Threshold Splitting Identity) (Python `0/0/0`, `77ce6dae9b21c46c`):** exact-Q/integer verification.
