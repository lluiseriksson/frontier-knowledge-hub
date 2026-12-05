# Sweep #6278 — Angular Interplay between Superconducting Ordering and Nonreciprocity Revealed by Angle-Resolved Spectroscopy in Nickelates: Constructive Lean 4 Universal Critical-Current Nonreciprocity Contrast proving forward/reverse critical currents `(icP, icM)` obey `min icP icM + Int.natAbs ((icP : Int) - (icM : Int)) = max icP icM`, vanishing (reciprocal transport) iff `icP = icM`. (`arXiv:2612.05291`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Minyi Xu, Junlong Wu, Yitian Guo, Xiaofang Fu, Ke Zhang, Huaqian Leng, Peng Li, Jiangping Hu, Liang Qiao ([arXiv:2612.05291](https://arxiv.org/abs/2612.05291))
- **Contribution:** `contributions/2026-12-04_nick-sc-nonrec-lean` (#6065)
- **Verification:** Python `0/0/0` (`8fe600b04b2f7064`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Critical-Current Nonreciprocity Contrast proving forward/reverse critical currents `(icP, icM)` obey `min icP icM + Int.natAbs ((icP : Int) - (icM : Int)) = max icP icM`, vanishing (reciprocal transport) iff `icP = icM`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Nickelate Superconducting Diode Critical-Current Nonreciprocity Identity) (`0/0/0`):** exact arithmetic audit (`8fe600b04b2f7064`).
