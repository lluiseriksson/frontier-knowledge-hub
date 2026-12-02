# Sweep #479 — Delta-Encoded Ising Engine for MIMO Detection: Constructive Lean 4 Proofs of eq:copy, Prop 1 Flip Margin, Exact Energy Delta & 64-State Orbit Audit (`arXiv:2612.01452`)

- **Date (UTC):** 2026-12-02T23:17:34Z
- **Original author(s):** Seungki Hong & Taekwang Jang ([arXiv:2612.01452](https://arxiv.org/abs/2612.01452))
- **Contribution:** `contributions/2026-12-02_delta-ising-mimo-copy-field-prop1-margin-and-cycle-counts-lean` (#462)
- **Verification:** Python `0/0/0` (`47c7aa033a287a90`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Proofs of `eq:copy`, Prop 1 Margin & Exact Delta Updates (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free):** proves shared-field copy identity, Proposition 1 synchronous flip guarantee for all `r >= -2T`, exact single-spin Ising energy delta & field-update recurrence, and a zero-axiom `eq:cycles` cert.
  - **200-Flip Trajectory, 12-Copy MIMO & 64-State Orbit Audit (`0/0/0`):** confirms bit-exact delta updates vs full recomputation (`200` flips), `eq:copy` on `M=3, P=4` MIMO blocks, and `T = 0` period `<= 2` across all `64` initial states.
