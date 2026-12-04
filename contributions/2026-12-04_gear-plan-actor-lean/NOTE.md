# GEAR: Bridging the Planner-Actor Gap via Gradient-Aligned Policy Extraction: Constructive Lean 4 Universal Planner-Actor Gap Contraction proving that whenever gradient-aligned actor value `vGear` improves baseline actor `vBase <= vGear <= vPlan`, the planner-actor suboptimality gap contracts `vPlan - vGear <= vPlan - vBase`

- **Original Paper:** Yao-Hui Li, Xin Li, Hasnaa Bennis, Meiju Li, Boya Zhang, Yingfang Yuan, Wei Pang, [arXiv:2612.04799](https://arxiv.org/abs/2612.04799)
- **Date (UTC):** 2026-12-04T18:59:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3fb9f72867c40653`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gear_plan_actor.py`](src/verify_gear_plan_actor.py), [`lean/GearPlanActor.lean`](lean/GearPlanActor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yao-Hui Li, Xin Li, Hasnaa Bennis, Meiju Li, Boya Zhang, Yingfang Yuan, Wei Pang ([arXiv:2612.04799](https://arxiv.org/abs/2612.04799), *GEAR: Bridging the Planner-Actor Gap via Gradient-Aligned Policy Extraction*) study GEAR: Bridging the Planner-Actor Gap via Gradient-Aligned Policy Extraction.

## Our Verified Contribution

1. **Universal Planner-Actor Gap Contraction proving that whenever gradient-aligned actor value `vGear` improves baseline actor `vBase <= vGear <= vPlan`, the planner-actor suboptimality gap contracts `vPlan - vGear <= vPlan - vBase` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GEAR Gradient-Aligned Planner-Actor Value-Gap Contraction) (Python `0/0/0`, `3fb9f72867c40653`):** exact-Q/integer verification.
