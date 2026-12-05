# Event Order as a Resource for Time Estimation in Experimental Non-Markovian Dynamics: Constructive Lean 4 Universal Event-Order Precision Gain proving adding positive event-order Fisher information `1 <= gain` to count-only Fisher information `base` strictly increases total precision `base < base + gain` with exact order advantage `(base + gain) - base = gain`.

- **Original Paper:** Jiming Zheng, Zhiyue Lu, [arXiv:2611.41898](https://arxiv.org/abs/2611.41898)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d5c854cc6b470a6f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_event_ord_clock.py`](src/verify_event_ord_clock.py), [`lean/EventOrdClock.lean`](lean/EventOrdClock.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiming Zheng, Zhiyue Lu ([arXiv:2611.41898](https://arxiv.org/abs/2611.41898), *Event Order as a Resource for Time Estimation in Experimental Non-Markovian Dynamics*) study Event Order as a Resource for Time Estimation in Experimental Non-Markovian Dynamics.

## Our Verified Contribution

1. **Universal Event-Order Precision Gain proving adding positive event-order Fisher information `1 <= gain` to count-only Fisher information `base` strictly increases total precision `base < base + gain` with exact order advantage `(base + gain) - base = gain`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Event-Order Fisher-Information Clock-Precision Enhancement Bound) (Python `0/0/0`, `d5c854cc6b470a6f`):** exact-Q/integer verification.
