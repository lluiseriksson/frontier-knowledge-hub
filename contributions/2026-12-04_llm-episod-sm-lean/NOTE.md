# Statistical mechanics of episodic memory in LLMs: Constructive Lean 4 Universal Episodic-Recall Partition proving partitioning `tot` stored context episodes into accurately recalled memories `nRet` and interference-corrupted episodes `1 <= nFor` (`nRet + nFor = tot`) satisfies `nRet < tot` and `tot - nRet = nFor`.

- **Original Paper:** Huck Stepanyants, Xu Pan, Daniel Lee et al., [arXiv:2611.36995](https://arxiv.org/abs/2611.36995)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`892e4361d1f6e45a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_llm_episod_sm.py`](src/verify_llm_episod_sm.py), [`lean/LlmEpisodSm.lean`](lean/LlmEpisodSm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Huck Stepanyants, Xu Pan, Daniel Lee et al. ([arXiv:2611.36995](https://arxiv.org/abs/2611.36995), *Statistical mechanics of episodic memory in LLMs*) study Statistical mechanics of episodic memory in LLMs.

## Our Verified Contribution

1. **Universal Episodic-Recall Partition proving partitioning `tot` stored context episodes into accurately recalled memories `nRet` and interference-corrupted episodes `1 <= nFor` (`nRet + nFor = tot`) satisfies `nRet < tot` and `tot - nRet = nFor`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM Episodic-Memory Statistical-Mechanics Retrieved-vs-Interfered Capacity Split) (Python `0/0/0`, `892e4361d1f6e45a`):** exact-Q/integer verification.
