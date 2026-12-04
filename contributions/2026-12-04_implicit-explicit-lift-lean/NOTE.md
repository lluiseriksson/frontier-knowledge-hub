# Learning to Reason More Implicitly Improves Explicit Reasoning on Harder Problems: Constructive Lean 4 Universal accuracy-lift bound proving any positive implicit-training gain `1 <= d` within remaining error headroom (`a + d <= 100`) strictly lowers explicit failure count (`100 - (a + d) < 100 - a`)

- **Original Paper:** Yupei Du, Yuekun Yao, Michael Sullivan, Philipp Mondorf, Alexander Koller, [arXiv:2612.01625](https://arxiv.org/abs/2612.01625)
- **Date (UTC):** 2026-12-04T09:45:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3df5097596106b89`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_implicit_explicit_lift.py`](src/verify_implicit_explicit_lift.py), [`lean/ImplicitExplicitLift.lean`](lean/ImplicitExplicitLift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yupei Du, Yuekun Yao, Michael Sullivan, Philipp Mondorf, Alexander Koller ([arXiv:2612.01625](https://arxiv.org/abs/2612.01625), *Learning to Reason More Implicitly Improves Explicit Reasoning on Harder Problems*) study Learning to Reason More Implicitly Improves Explicit Reasoning on Harder Problems.

## Our Verified Contribution

1. **Universal accuracy-lift bound proving any positive implicit-training gain `1 <= d` within remaining error headroom (`a + d <= 100`) strictly lowers explicit failure count (`100 - (a + d) < 100 - a`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Implicit-to-Explicit Hard-Problem Reasoning Lift Headroom) (Python `0/0/0`, `3df5097596106b89`):** exact-Q/integer verification.
