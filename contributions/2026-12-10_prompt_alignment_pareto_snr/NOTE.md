# How Few Labels Suffice for Prompt Alignment? An SNR Analysis with Legal Domain Validation (`arXiv:2612.09800`)

- **Cycle:** `#2838` | **Contrib:** `#23228` | **Sweep:** `#25739`
- **Opportunity ID:** `OPP-2026-12-10-25644`
- **Domain:** `Machine Learning & Legal NLP Alignment, Pareto Prompt Optimization SNR (cs.LG, cs.AI, cs.CL)`
- **Python Verifier (`-W error`):** [`verify_prompt_alignment_snr.py`](./verify_prompt_alignment_snr.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=023a40ec7731f520d03dcef914a6757b2a8516a9af4fe65d7ec6bd3d76eed190`
- **Lean 4.36.0 Module:** [`PromptAlignmentSNR.lean`](./PromptAlignmentSNR.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact equivalence between F1 delta-method variance 4r(1-r)/(1+r)^4 and mu(1-mu)(2-mu)^2/2, Bernoulli variance cap <= 1/4, and N=120 balanced SNR split (6/25 vs 3/55).

- Verified 3 exact-Q suites covering zero-FP F1 delta variance equivalence, Bernoulli square-completion <= 1/4, and N=120 Pareto SNR ratios
- Formalized 20 Init-only Lean 4.36.0 theorems including bernoulli_scaled_cap, bernoulli_square_completion, and slepian_product_unit_bound (ALL_ZERO_BAD)
