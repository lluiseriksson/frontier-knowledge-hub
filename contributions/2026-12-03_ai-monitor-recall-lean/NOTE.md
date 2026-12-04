# Evidence and Trends in AI Monitorability: Constructive Lean 4 Universal AI-monitorability completeness equivalence proving that among `T` misbehavior incidents (`c <= T` caught by an AI monitor), zero undetected incidents (`T - c = 0`) holds IFF 100% incident recall (`c = T`)

- **Original Paper:** Jordan Taylor, Nix Goldowsky-Dill, Thomas Read, Satvik Golechha, Rogan Inglis, Ed Fage, [arXiv:2612.03862](https://arxiv.org/abs/2612.03862)
- **Date (UTC):** 2026-12-04T04:50:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e999d410c7ec4344`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ai_monitor_recall.py`](src/verify_ai_monitor_recall.py), [`lean/AiMonitorRecall.lean`](lean/AiMonitorRecall.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jordan Taylor, Nix Goldowsky-Dill, Thomas Read, Satvik Golechha, Rogan Inglis, Ed Fage ([arXiv:2612.03862](https://arxiv.org/abs/2612.03862), *Evidence and Trends in AI Monitorability*) study Evidence and Trends in AI Monitorability.

## Our Verified Contribution

1. **Universal AI-monitorability completeness equivalence proving that among `T` misbehavior incidents (`c <= T` caught by an AI monitor), zero undetected incidents (`T - c = 0`) holds IFF 100% incident recall (`c = T`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AI Monitorability Incident-Detection Completeness Equivalence) (Python `0/0/0`, `e999d410c7ec4344`):** exact-Q/integer verification.
