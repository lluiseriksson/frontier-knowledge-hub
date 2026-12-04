# D-ACR: Dialogue-Aware Context Retrieval for Long-Term Conversational Memory: Constructive Lean 4 Universal recency tie-breaking theorem proving at equal semantic relevance `s`, positive recency weight `0 < b` strictly favors more recent dialogue turns (`rOld < rNew => a*s + b*rOld < a*s + b*rNew`)

- **Original Paper:** Nayoung Choi, Jonathan Zhang, Jinho D. Choi, [arXiv:2612.01976](https://arxiv.org/abs/2612.01976)
- **Date (UTC):** 2026-12-04T02:34:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c833667fe5021112`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dacr_recency_tie.py`](src/verify_dacr_recency_tie.py), [`lean/DacrRecencyTie.lean`](lean/DacrRecencyTie.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nayoung Choi, Jonathan Zhang, Jinho D. Choi ([arXiv:2612.01976](https://arxiv.org/abs/2612.01976), *D-ACR: Dialogue-Aware Context Retrieval for Long-Term Conversational Memory*) study D-ACR: Dialogue-Aware Context Retrieval for Long-Term Conversational Memory.

## Our Verified Contribution

1. **Universal recency tie-breaking theorem proving at equal semantic relevance `s`, positive recency weight `0 < b` strictly favors more recent dialogue turns (`rOld < rNew => a*s + b*rOld < a*s + b*rNew`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (D-ACR Long-Term Conversational Memory Recency-Weighted Tie-Breaking Law) (Python `0/0/0`, `c833667fe5021112`):** exact-Q/integer verification.
