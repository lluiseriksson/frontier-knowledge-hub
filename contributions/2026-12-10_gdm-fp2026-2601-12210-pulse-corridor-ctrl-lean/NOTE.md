# formal-papers-2026: Output Corridor Control Problem by Pulse-Modulated Feedback (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Medvedev-Proskurnikov), [github:google-deepmind/formal-papers-2026/2601.12210](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12210)
- **Date (UTC):** 2026-12-11T07:17:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3575c6feafe450e6`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_pulse_corridor_ctrl.py`](src/verify_gdm_pulse_corridor_ctrl.py), [`lean/GdmPulseCorridorCtrl.lean`](lean/GdmPulseCorridorCtrl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12210](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12210)) formalizes Medvedev and Proskurnikov's solvability conditions for pulse-modulated output corridor control in Lean 4.

## Our Verified Contribution

1. **Universal Invariant-Corridor Poincare Map Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Pulse-Modulated Corridor Control Audit (Python `0/0/0`, `3575c6feafe450e6`):** exact rational/integer audit.
