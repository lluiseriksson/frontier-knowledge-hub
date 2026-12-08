# Sweep #18721 — Shannon & Kolmogorov Effectiveness Decoupling Exposure Gain from Guardrails (`arXiv:2612.09757`, Cycle #1604)

- **Date:** 2026-12-08
- **Paper:** *Kestrel: Knowledge Decoupling for LLM Unlearning Evaluation*, `arXiv:2612.09757` (`LLM Unlearning Evaluation & Information Theory (cs.CL, cs.CR)`)
- **Contribution:** [#17454 — `contributions/2026-12-08_kestrel_unlearning_decoupling/NOTE.md`](../contributions/2026-12-08_kestrel_unlearning_decoupling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18751` | **Lemma ID:** `LEM-2026-12-08-333316963`
- **Verification:** **CLEAN PASS** — python -W error verify_kestrel_unlearning_decoupling.py -> CHECKS=39/39, OVERALL: ALL PASS; lean -DwarningAsError=true KestrelUnlearningDecoupling.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `73c081450117f82d22c946f2a1b93bd15dd4be0240e522ff76a5e4acd1257456`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact bit-entropy Shannon effectiveness E_S = G_S(hat)/G_S(+) verification over uniform synthetic ensembles H = N*S*log2(V) separating selective forgetting from amplification (>1) and collapse (<0)
Exact reference-relative Kolmogorov decoupling identity G_K(x; theta, theta_ref) = mem_K(x, theta) - mem_K(x, theta_ref) canceling uncomputable K(x) identically
Exact diagnostic matrix checks separating guardrail surface refusal (0% accuracy, E_K=9/10) and collateral non-target damage from true selective erasure (E_K=0, Delta_non=0)
