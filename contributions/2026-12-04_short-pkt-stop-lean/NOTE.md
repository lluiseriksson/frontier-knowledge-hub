# Short-Packet Communication With Noisy Stop Feedback: Fundamental Bounds and Explicit Codes: Constructive Lean 4 Universal Stop-Feedback Blocklength Savings proving positive saved channel uses `saved >= 1` under `nStop + saved = nMax` guarantees `nStop < nMax`

- **Original Paper:** Johan Östman, [arXiv:2612.04737](https://arxiv.org/abs/2612.04737)
- **Date (UTC):** 2026-12-04T18:59:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`80654774ba81d9be`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_short_pkt_stop.py`](src/verify_short_pkt_stop.py), [`lean/ShortPktStop.lean`](lean/ShortPktStop.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Johan Östman ([arXiv:2612.04737](https://arxiv.org/abs/2612.04737), *Short-Packet Communication With Noisy Stop Feedback: Fundamental Bounds and Explicit Codes*) study Short-Packet Communication With Noisy Stop Feedback: Fundamental Bounds and Explicit Codes.

## Our Verified Contribution

1. **Universal Stop-Feedback Blocklength Savings proving positive saved channel uses `saved >= 1` under `nStop + saved = nMax` guarantees `nStop < nMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Short-Packet Noisy Stop-Feedback Early-Termination Blocklength Bound) (Python `0/0/0`, `80654774ba81d9be`):** exact-Q/integer verification.
