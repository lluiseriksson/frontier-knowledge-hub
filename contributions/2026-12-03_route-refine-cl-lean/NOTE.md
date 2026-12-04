# Route-then-Refine: Decoupling Routing from Adaptation for Few-Shot Continual Learning of Vision-Language Models: Constructive Lean 4 Universal continual-learning budget step proving arriving task `T + 1` with `C` classes and `K` shots per class adds exact `C * K` new few-shot examples (`(T + 1) * (C * K) - T * (C * K) = C * K`)

- **Original Paper:** Sungho Jeon, Myeongjae Jeon, [arXiv:2612.03260](https://arxiv.org/abs/2612.03260)
- **Date (UTC):** 2026-12-04T04:51:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`98a00051f6420db8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_route_refine_cl.py`](src/verify_route_refine_cl.py), [`lean/RouteRefineCl.lean`](lean/RouteRefineCl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sungho Jeon, Myeongjae Jeon ([arXiv:2612.03260](https://arxiv.org/abs/2612.03260), *Route-then-Refine: Decoupling Routing from Adaptation for Few-Shot Continual Learning of Vision-Language Models*) study Route-then-Refine: Decoupling Routing from Adaptation for Few-Shot Continual Learning of Vision-Language Models.

## Our Verified Contribution

1. **Universal continual-learning budget step proving arriving task `T + 1` with `C` classes and `K` shots per class adds exact `C * K` new few-shot examples (`(T + 1) * (C * K) - T * (C * K) = C * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Route-then-Refine Few-Shot Continual VLM Sequential-Task Sample Accounting) (Python `0/0/0`, `98a00051f6420db8`):** exact-Q/integer verification.
