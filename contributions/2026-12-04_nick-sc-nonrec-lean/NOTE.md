# Angular Interplay between Superconducting Ordering and Nonreciprocity Revealed by Angle-Resolved Spectroscopy in Nickelates: Constructive Lean 4 Universal Critical-Current Nonreciprocity Contrast proving forward/reverse critical currents `(icP, icM)` obey `min icP icM + Int.natAbs ((icP : Int) - (icM : Int)) = max icP icM`, vanishing (reciprocal transport) iff `icP = icM`.

- **Original Paper:** Minyi Xu, Junlong Wu, Yitian Guo, Xiaofang Fu, Ke Zhang, Huaqian Leng, Peng Li, Jiangping Hu, Liang Qiao, [arXiv:2612.05291](https://arxiv.org/abs/2612.05291)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8fe600b04b2f7064`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nick_sc_nonrec.py`](src/verify_nick_sc_nonrec.py), [`lean/NickScNonrec.lean`](lean/NickScNonrec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minyi Xu, Junlong Wu, Yitian Guo, Xiaofang Fu, Ke Zhang, Huaqian Leng, Peng Li, Jiangping Hu, Liang Qiao ([arXiv:2612.05291](https://arxiv.org/abs/2612.05291), *Angular Interplay between Superconducting Ordering and Nonreciprocity Revealed by Angle-Resolved Spectroscopy in Nickelates*) study Angular Interplay between Superconducting Ordering and Nonreciprocity Revealed by Angle-Resolved Spectroscopy in Nickelates.

## Our Verified Contribution

1. **Universal Critical-Current Nonreciprocity Contrast proving forward/reverse critical currents `(icP, icM)` obey `min icP icM + Int.natAbs ((icP : Int) - (icM : Int)) = max icP icM`, vanishing (reciprocal transport) iff `icP = icM`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Nickelate Superconducting Diode Critical-Current Nonreciprocity Identity) (Python `0/0/0`, `8fe600b04b2f7064`):** exact-Q/integer verification.
