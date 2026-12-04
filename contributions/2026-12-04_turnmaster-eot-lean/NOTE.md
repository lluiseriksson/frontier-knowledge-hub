# TurnMaster: A Synthetic Spoken Dialogue Benchmark for Voicebot End-Of-Turn detection: Constructive Lean 4 Universal EOT Latency Slack Conservation proving silence-threshold delay `tPause` plus detector inference `tDec` within SLA `tSla` strictly saves latency when detector speed improves `tDecFast < tDec`

- **Original Paper:** Camille Lavigne, Youness Dkhissi (LIUM), Valentin Vielzeuf, Antoine Caubri{è}re, Olivier Zhang, Jean-Emile Dartois, [arXiv:2612.05554](https://arxiv.org/abs/2612.05554)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bf458904ad1c8664`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_turnmaster_eot.py`](src/verify_turnmaster_eot.py), [`lean/TurnmasterEot.lean`](lean/TurnmasterEot.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Camille Lavigne, Youness Dkhissi (LIUM), Valentin Vielzeuf, Antoine Caubri{è}re, Olivier Zhang, Jean-Emile Dartois ([arXiv:2612.05554](https://arxiv.org/abs/2612.05554), *TurnMaster: A Synthetic Spoken Dialogue Benchmark for Voicebot End-Of-Turn detection*) study TurnMaster: A Synthetic Spoken Dialogue Benchmark for Voicebot End-Of-Turn detection.

## Our Verified Contribution

1. **Universal EOT Latency Slack Conservation proving silence-threshold delay `tPause` plus detector inference `tDec` within SLA `tSla` strictly saves latency when detector speed improves `tDecFast < tDec` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TurnMaster End-of-Turn Voicebot Latency Deadline Bound) (Python `0/0/0`, `bf458904ad1c8664`):** exact-Q/integer verification.
