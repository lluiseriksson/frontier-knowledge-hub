# Sweep #3045 — Adaptive Query-Conditional Fusion for Egocentric Natural Language Query Grounding: Constructive Lean 4 Universal temporal-grounding partition proving any localized answer interval `[ts, te] subseteq [0, T]` has duration `te - ts <= T` and splits the full egocentric video exactly into `ts + (te - ts) + (T - te) = T` (`arXiv:2612.03792`)

- **Date (UTC):** 2026-12-04T04:50:51Z
- **Original author(s):** Enmin Zhong, Carlos R. del-Blanco, Fernando Jaureguizar, Narciso Garc\'ia ([arXiv:2612.03792](https://arxiv.org/abs/2612.03792))
- **Contribution:** `contributions/2026-12-03_aqcf-ego-nlq-span-lean` (#2954)
- **Verification:** Python `0/0/0` (`8ee841f6cecf602c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal temporal-grounding partition proving any localized answer interval `[ts, te] subseteq [0, T]` has duration `te - ts <= T` and splits the full egocentric video exactly into `ts + (te - ts) + (T - te) = T` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Egocentric NLQ Grounding Localized Temporal-Span Containment Bound) (`0/0/0`):** exact arithmetic audit (`8ee841f6cecf602c`).
