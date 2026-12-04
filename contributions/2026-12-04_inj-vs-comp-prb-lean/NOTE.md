# Separating Injection Presence from Executor Compromise in Residual-Stream Probes of Multi-Agent LLM Pipelines: Constructive Lean 4 Universal Injection-Compromise Inclusion Bound proving compromised runs `nComp <= nInj` inside injected traces `nInj <= nTot` enforce `nComp <= nTot ∧ nInj - nComp <= nTot - nComp`

- **Original Paper:** Mariame Diabate, Oudoum Ali Houmed, Eyiara Oladipo, Ifeoluwa Jayeola, Elena Ajayi, Chijioke Ubajaka, Anagha Late, Lawrence Wagner, [arXiv:2612.04649](https://arxiv.org/abs/2612.04649)
- **Date (UTC):** 2026-12-04T18:58:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c18cee1657f3d876`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_inj_vs_comp_prb.py`](src/verify_inj_vs_comp_prb.py), [`lean/InjVsCompPrb.lean`](lean/InjVsCompPrb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mariame Diabate, Oudoum Ali Houmed, Eyiara Oladipo, Ifeoluwa Jayeola, Elena Ajayi, Chijioke Ubajaka, Anagha Late, Lawrence Wagner ([arXiv:2612.04649](https://arxiv.org/abs/2612.04649), *Separating Injection Presence from Executor Compromise in Residual-Stream Probes of Multi-Agent LLM Pipelines*) study Separating Injection Presence from Executor Compromise in Residual-Stream Probes of Multi-Agent LLM Pipelines.

## Our Verified Contribution

1. **Universal Injection-Compromise Inclusion Bound proving compromised runs `nComp <= nInj` inside injected traces `nInj <= nTot` enforce `nComp <= nTot ∧ nInj - nComp <= nTot - nComp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Agent Injection-Presence vs Executor-Compromise Inclusion Chain) (Python `0/0/0`, `c18cee1657f3d876`):** exact-Q/integer verification.
