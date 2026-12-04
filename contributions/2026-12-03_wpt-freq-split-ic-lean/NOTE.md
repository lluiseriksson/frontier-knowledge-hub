# A Frequency-Splitting-Based Implant-Side IC for Wireless Power Transfer and Bidirectional Communication: Constructive Lean 4 Universal over-coupled resonator splitting identity proving symmetric even/odd split frequencies `f0 - df` and `f0 + df` (`df <= f0`) satisfy exact center conservation `(f0 - df) + (f0 + df) = 2 * f0` and bandwidth separation `(f0 + df) - (f0 - df) = 2 * df`

- **Original Paper:** Yu Huang, Swarnava Ghosh, Eric Liu, Yongkang Cheng, Ping-Hsuan Hsieh, Roman Genov, [arXiv:2612.01064](https://arxiv.org/abs/2612.01064)
- **Date (UTC):** 2026-12-04T07:17:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb20c9c8887c18a5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wpt_freq_split_ic.py`](src/verify_wpt_freq_split_ic.py), [`lean/WptFreqSplitIc.lean`](lean/WptFreqSplitIc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu Huang, Swarnava Ghosh, Eric Liu, Yongkang Cheng, Ping-Hsuan Hsieh, Roman Genov ([arXiv:2612.01064](https://arxiv.org/abs/2612.01064), *A Frequency-Splitting-Based Implant-Side IC for Wireless Power Transfer and Bidirectional Communication*) study A Frequency-Splitting-Based Implant-Side IC for Wireless Power Transfer and Bidirectional Communication.

## Our Verified Contribution

1. **Universal over-coupled resonator splitting identity proving symmetric even/odd split frequencies `f0 - df` and `f0 + df` (`df <= f0`) satisfy exact center conservation `(f0 - df) + (f0 + df) = 2 * f0` and bandwidth separation `(f0 + df) - (f0 - df) = 2 * df` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Frequency-Splitting Implant-WPT Even/Odd Mode-Symmetry Law) (Python `0/0/0`, `eb20c9c8887c18a5`):** exact-Q/integer verification.
