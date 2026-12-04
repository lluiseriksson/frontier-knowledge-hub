# Prompt Injection as a Systemic Vulnerability in LLM-Based Tools: Threat Models, Empirical Analysis, and Mitigation Strategies: Constructive Lean 4 Universal Injection-Mitigation Accounting proving blocked prompt injections `nBlk` plus bypassed payloads `nByp` (`nBlk + nByp = nTot`) satisfy `nBlk <= nTot ∧ nTot - nBlk = nByp`

- **Original Paper:** Mukesh Mani Tripathi, Damodar Dhital, Himal Aryal, [arXiv:2612.04847](https://arxiv.org/abs/2612.04847)
- **Date (UTC):** 2026-12-04T18:59:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`38a1bf6c63fd6a13`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_prompt_inj_sys.py`](src/verify_prompt_inj_sys.py), [`lean/PromptInjSys.lean`](lean/PromptInjSys.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mukesh Mani Tripathi, Damodar Dhital, Himal Aryal ([arXiv:2612.04847](https://arxiv.org/abs/2612.04847), *Prompt Injection as a Systemic Vulnerability in LLM-Based Tools: Threat Models, Empirical Analysis, and Mitigation Strategies*) study Prompt Injection as a Systemic Vulnerability in LLM-Based Tools: Threat Models, Empirical Analysis, and Mitigation Strategies.

## Our Verified Contribution

1. **Universal Injection-Mitigation Accounting proving blocked prompt injections `nBlk` plus bypassed payloads `nByp` (`nBlk + nByp = nTot`) satisfy `nBlk <= nTot ∧ nTot - nBlk = nByp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Systemic Prompt-Injection Mitigation Blocked-vs-Bypassed Partition Conservation) (Python `0/0/0`, `38a1bf6c63fd6a13`):** exact-Q/integer verification.
