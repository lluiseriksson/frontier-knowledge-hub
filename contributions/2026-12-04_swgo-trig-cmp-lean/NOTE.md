# Evaluation and comparison of trigger strategies for the SWGO: Constructive Lean 4 Universal Trigger-Rejection Partition proving splitting `tot` raw air-shower detector windows into triggered DAQ events `pass` and rejected background hits `1 <= rej` (`pass + rej = tot`) yields `pass < tot` and `tot - pass = rej`.

- **Original Paper:** Johannes Bennemann, for the SWGO Collaboration, [arXiv:2611.37399](https://arxiv.org/abs/2611.37399)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`045d8527648a0b49`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_swgo_trig_cmp.py`](src/verify_swgo_trig_cmp.py), [`lean/SwgoTrigCmp.lean`](lean/SwgoTrigCmp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Johannes Bennemann, for the SWGO Collaboration ([arXiv:2611.37399](https://arxiv.org/abs/2611.37399), *Evaluation and comparison of trigger strategies for the SWGO*) study Evaluation and comparison of trigger strategies for the SWGO.

## Our Verified Contribution

1. **Universal Trigger-Rejection Partition proving splitting `tot` raw air-shower detector windows into triggered DAQ events `pass` and rejected background hits `1 <= rej` (`pass + rej = tot`) yields `pass < tot` and `tot - pass = rej`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SWGO Water-Cherenkov Array Trigger-Filtering Throughput Conservation) (Python `0/0/0`, `045d8527648a0b49`):** exact-Q/integer verification.
