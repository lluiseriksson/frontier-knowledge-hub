# A Shared Control Architecture for In-Space Satellite Servicing: Constructive Lean 4 Universal Shared-Control Authority Safety Envelope proving blending operator command `uH` and autonomy command `uA` with authority weight `alpha <= A` guarantees blended torque stays within `[A * min uH uA, A * max uH uA]`

- **Original Paper:** Maximilian Mühlbauer, Michael Panzirsch, Bernhard Brunner, Roberto Lampariello, Benedikt Pleintinger, Thomas Hulin, Freek Stulp, Alin Albu-Schäffer, João Silvério, [arXiv:2612.05862](https://arxiv.org/abs/2612.05862)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c537548d061bfd39`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sat_serv_shctrl.py`](src/verify_sat_serv_shctrl.py), [`lean/SatServShctrl.lean`](lean/SatServShctrl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maximilian Mühlbauer, Michael Panzirsch, Bernhard Brunner, Roberto Lampariello, Benedikt Pleintinger, Thomas Hulin, Freek Stulp, Alin Albu-Schäffer, João Silvério ([arXiv:2612.05862](https://arxiv.org/abs/2612.05862), *A Shared Control Architecture for In-Space Satellite Servicing*) study A Shared Control Architecture for In-Space Satellite Servicing.

## Our Verified Contribution

1. **Universal Shared-Control Authority Safety Envelope proving blending operator command `uH` and autonomy command `uA` with authority weight `alpha <= A` guarantees blended torque stays within `[A * min uH uA, A * max uH uA]` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (In-Space Satellite Servicing Shared-Control Convex Blending Envelope) (Python `0/0/0`, `c537548d061bfd39`):** exact-Q/integer verification.
