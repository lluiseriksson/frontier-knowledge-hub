# SoK: Mapping LLM Agent Guardrails Against Real-World Incidents: Constructive Lean 4 Universal Guardrail-Coverage Upgrade Conservation proving adding guardrails covering `1 <= k <= unc` previously exposed incidents strictly lifts mitigated count `mit < mit + k` under fixed taxonomy `(mit + k) + (unc - k) = mit + unc`

- **Original Paper:** Yipu Dou, [arXiv:2612.06023](https://arxiv.org/abs/2612.06023)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fac72a728d72cd41`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sok_agt_guard.py`](src/verify_sok_agt_guard.py), [`lean/SokAgtGuard.lean`](lean/SokAgtGuard.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yipu Dou ([arXiv:2612.06023](https://arxiv.org/abs/2612.06023), *SoK: Mapping LLM Agent Guardrails Against Real-World Incidents*) study SoK: Mapping LLM Agent Guardrails Against Real-World Incidents.

## Our Verified Contribution

1. **Universal Guardrail-Coverage Upgrade Conservation proving adding guardrails covering `1 <= k <= unc` previously exposed incidents strictly lifts mitigated count `mit < mit + k` under fixed taxonomy `(mit + k) + (unc - k) = mit + unc` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM Agent Guardrail Real-World Incident Coverage Conservation) (Python `0/0/0`, `fac72a728d72cd41`):** exact-Q/integer verification.
