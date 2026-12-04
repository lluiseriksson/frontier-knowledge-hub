# Toward an Adaptive Optimizer for Generative Inference with Large Language Models: Constructive Lean 4 Universal End-to-End Inference SLO Bound proving lowering decode latency `tDec' <= tDec` under prefill `tPre` and SLO ceiling `tPre + tDec <= tSlo` preserves SLO compliance `tPre + tDec' <= tSlo` and increases latency slack `tSlo - (tPre + tDec) <= tSlo - (tPre + tDec')`

- **Original Paper:** Ruben Mayer, Nikita Agrawal, Alisa Pogodaeva, [arXiv:2612.05420](https://arxiv.org/abs/2612.05420)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e4fa6eb744597b56`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adapt_opt_geninf.py`](src/verify_adapt_opt_geninf.py), [`lean/AdaptOptGeninf.lean`](lean/AdaptOptGeninf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruben Mayer, Nikita Agrawal, Alisa Pogodaeva ([arXiv:2612.05420](https://arxiv.org/abs/2612.05420), *Toward an Adaptive Optimizer for Generative Inference with Large Language Models*) study Toward an Adaptive Optimizer for Generative Inference with Large Language Models.

## Our Verified Contribution

1. **Universal End-to-End Inference SLO Bound proving lowering decode latency `tDec' <= tDec` under prefill `tPre` and SLO ceiling `tPre + tDec <= tSlo` preserves SLO compliance `tPre + tDec' <= tSlo` and increases latency slack `tSlo - (tPre + tDec) <= tSlo - (tPre + tDec')` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Adaptive Generative-Inference Optimizer Prefill-Decode SLO Feasibility Bound) (Python `0/0/0`, `e4fa6eb744597b56`):** exact-Q/integer verification.
