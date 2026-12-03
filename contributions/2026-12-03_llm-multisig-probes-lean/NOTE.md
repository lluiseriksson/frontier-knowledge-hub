# Multi-Signal Internal-State Online Quality Monitoring for LLM Serving: Constructive Lean 4 Universal Shared-Hidden-State Multi-Probe vs Text-Judge Amortized Cost Dominance

- **Original Paper:** Yibo Zhao, Nengneng Yu, Sixian Xiong, Yunze Zhao, Zaoxing Liu, [arXiv:2612.03021](https://arxiv.org/abs/2612.03021)
- **Date (UTC):** 2026-12-03T17:03:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3f14b0bad531eef9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llm_multisig_probes.py`](src/verify_llm_multisig_probes.py), [`lean/LlmMultisigProbes.lean`](lean/LlmMultisigProbes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yibo Zhao, Nengneng Yu, Sixian Xiong, Yunze Zhao, Zaoxing Liu ([arXiv:2612.03021](https://arxiv.org/abs/2612.03021), *Multi-Signal Internal-State Online Quality Monitoring for LLM Serving*) run multiple lightweight internal-state probes concurrently during LLM generation to detect hallucinations and prompt injections online.

## Our Verified Contribution

1. **Universal Shared-Hidden-State Multi-Probe vs Text-Judge Amortized Cost Dominance (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Multi-Probe Amortized FLOP Savings Audit (Python `0/0/0`, `3f14b0bad531eef9`):** exact-Q/integer verification.
