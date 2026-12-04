# Adaptive Query-Conditional Fusion for Egocentric Natural Language Query Grounding: Constructive Lean 4 Universal temporal-grounding partition proving any localized answer interval `[ts, te] subseteq [0, T]` has duration `te - ts <= T` and splits the full egocentric video exactly into `ts + (te - ts) + (T - te) = T`

- **Original Paper:** Enmin Zhong, Carlos R. del-Blanco, Fernando Jaureguizar, Narciso Garc\'ia, [arXiv:2612.03792](https://arxiv.org/abs/2612.03792)
- **Date (UTC):** 2026-12-04T04:50:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8ee841f6cecf602c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aqcf_ego_nlq_span.py`](src/verify_aqcf_ego_nlq_span.py), [`lean/AqcfEgoNlqSpan.lean`](lean/AqcfEgoNlqSpan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Enmin Zhong, Carlos R. del-Blanco, Fernando Jaureguizar, Narciso Garc\'ia ([arXiv:2612.03792](https://arxiv.org/abs/2612.03792), *Adaptive Query-Conditional Fusion for Egocentric Natural Language Query Grounding*) study Adaptive Query-Conditional Fusion for Egocentric Natural Language Query Grounding.

## Our Verified Contribution

1. **Universal temporal-grounding partition proving any localized answer interval `[ts, te] subseteq [0, T]` has duration `te - ts <= T` and splits the full egocentric video exactly into `ts + (te - ts) + (T - te) = T` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Egocentric NLQ Grounding Localized Temporal-Span Containment Bound) (Python `0/0/0`, `8ee841f6cecf602c`):** exact-Q/integer verification.
