# SERA: Coupling Representative Selection and Budget Allocation for Video Token Compression: Constructive Lean 4 Universal token-budget allocation law proving shifting `d <= bAux` tokens from auxiliary frames to representative keyframes preserves the total video token budget `B` (`(bRep + d) + (bAux - d) = bRep + bAux`)

- **Original Paper:** Yangjian Chen, Yiting Wang, Libin Ma, Baokun Pan, Xing Gao, [arXiv:2612.01812](https://arxiv.org/abs/2612.01812)
- **Date (UTC):** 2026-12-04T09:44:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`106344684c2b6539`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sera_vid_tok_budget.py`](src/verify_sera_vid_tok_budget.py), [`lean/SeraVidTokBudget.lean`](lean/SeraVidTokBudget.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yangjian Chen, Yiting Wang, Libin Ma, Baokun Pan, Xing Gao ([arXiv:2612.01812](https://arxiv.org/abs/2612.01812), *SERA: Coupling Representative Selection and Budget Allocation for Video Token Compression*) study SERA: Coupling Representative Selection and Budget Allocation for Video Token Compression.

## Our Verified Contribution

1. **Universal token-budget allocation law proving shifting `d <= bAux` tokens from auxiliary frames to representative keyframes preserves the total video token budget `B` (`(bRep + d) + (bAux - d) = bRep + bAux`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SERA Video-Token Compression Budget Conservation) (Python `0/0/0`, `106344684c2b6539`):** exact-Q/integer verification.
