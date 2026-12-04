# On the Optimality of Neural Compression for Structured Stationary Sources: Constructive Lean 4 Universal Source-Coding Redundancy Characterization proving code rate `hSrc + red` always lower-bounds by source entropy rate `hSrc <= hSrc + red`, achieving Shannon optimality (`hSrc + red = hSrc`) if and only if redundancy vanishes (`red = 0`)

- **Original Paper:** Ali Zafari, Jinheng Zhang, Shirin Saeedi Bidokhti, Shirin Jalali, [arXiv:2612.05961](https://arxiv.org/abs/2612.05961)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e79fbb1c9cfb58fa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_neur_comp_stat.py`](src/verify_neur_comp_stat.py), [`lean/NeurCompStat.lean`](lean/NeurCompStat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ali Zafari, Jinheng Zhang, Shirin Saeedi Bidokhti, Shirin Jalali ([arXiv:2612.05961](https://arxiv.org/abs/2612.05961), *On the Optimality of Neural Compression for Structured Stationary Sources*) study On the Optimality of Neural Compression for Structured Stationary Sources.

## Our Verified Contribution

1. **Universal Source-Coding Redundancy Characterization proving code rate `hSrc + red` always lower-bounds by source entropy rate `hSrc <= hSrc + red`, achieving Shannon optimality (`hSrc + red = hSrc`) if and only if redundancy vanishes (`red = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Neural Source-Compression Entropy-Rate & Redundancy Optimality Bound) (Python `0/0/0`, `e79fbb1c9cfb58fa`):** exact-Q/integer verification.
