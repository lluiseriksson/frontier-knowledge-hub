# The Clock Is the Label: Learning Procedural Representations from Instructional Video: Constructive Lean 4 Universal Procedural-Timestamp Additivity proving ordered instructional steps `t1 <= t2` and `t2 <= t3` satisfy exact duration telescoping `(t2 - t1) + (t3 - t2) = t3 - t1`

- **Original Paper:** Luigi Seminara, Hai Nguyen-Truong, Antonino Furnari, Lorenzo Torresani, [arXiv:2612.04679](https://arxiv.org/abs/2612.04679)
- **Date (UTC):** 2026-12-04T18:58:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`172728d760101d8f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_clock_proc_vid.py`](src/verify_clock_proc_vid.py), [`lean/ClockProcVid.lean`](lean/ClockProcVid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luigi Seminara, Hai Nguyen-Truong, Antonino Furnari, Lorenzo Torresani ([arXiv:2612.04679](https://arxiv.org/abs/2612.04679), *The Clock Is the Label: Learning Procedural Representations from Instructional Video*) study The Clock Is the Label: Learning Procedural Representations from Instructional Video.

## Our Verified Contribution

1. **Universal Procedural-Timestamp Additivity proving ordered instructional steps `t1 <= t2` and `t2 <= t3` satisfy exact duration telescoping `(t2 - t1) + (t3 - t2) = t3 - t1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Instructional Video Procedural-Clock Duration Additivity Identity) (Python `0/0/0`, `172728d760101d8f`):** exact-Q/integer verification.
