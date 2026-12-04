# SpecRouter: Reusable Payoff Prediction for Cost-Aware Speculative Decoding: Constructive Lean 4 Universal speculative-routing criterion proving routing to speculation whenever expected acceptance savings strictly beat draft overhead (`cDraft < gAcc`) guarantees strictly positive net payoff (`1 <= gAcc - cDraft` and `cDraft + (gAcc - cDraft) = gAcc`)

- **Original Paper:** Shrenik Bhansali, Kumar Gaurav, Amol Ambardekar, Saptarshi Mitra, Karthik Vijayan, Larry Heck, [arXiv:2612.00644](https://arxiv.org/abs/2612.00644)
- **Date (UTC):** 2026-12-04T12:05:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c98af9233604e833`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_specrouter_payoff.py`](src/verify_specrouter_payoff.py), [`lean/SpecrouterPayoff.lean`](lean/SpecrouterPayoff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shrenik Bhansali, Kumar Gaurav, Amol Ambardekar, Saptarshi Mitra, Karthik Vijayan, Larry Heck ([arXiv:2612.00644](https://arxiv.org/abs/2612.00644), *SpecRouter: Reusable Payoff Prediction for Cost-Aware Speculative Decoding*) study SpecRouter: Reusable Payoff Prediction for Cost-Aware Speculative Decoding.

## Our Verified Contribution

1. **Universal speculative-routing criterion proving routing to speculation whenever expected acceptance savings strictly beat draft overhead (`cDraft < gAcc`) guarantees strictly positive net payoff (`1 <= gAcc - cDraft` and `cDraft + (gAcc - cDraft) = gAcc`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SpecRouter Cost-Aware Speculative-Decoding Positive-Payoff Criterion) (Python `0/0/0`, `c98af9233604e833`):** exact-Q/integer verification.
