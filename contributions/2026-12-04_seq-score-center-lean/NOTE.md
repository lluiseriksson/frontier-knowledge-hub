# Sequence-Level Score Centering Stabilizes Off-Policy LLM Reinforcement Learning: Constructive Lean 4 Universal score-centering invariance proving for any pair of sequence rewards `(r1, r2)` with exact mean `m` (`r1 + r2 = 2 * m`), centered advantages sum identically to zero (`(r1 - m) + (r2 - m) = 0`) and remain invariant under uniform reward shifts `c` (`(r1 + c) - (m + c) = r1 - m`) on `Int`

- **Original Paper:** Ruixiang Zhang, [arXiv:2612.02448](https://arxiv.org/abs/2612.02448)
- **Date (UTC):** 2026-12-04T09:44:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6d6c317920cca6cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_seq_score_center.py`](src/verify_seq_score_center.py), [`lean/SeqScoreCenter.lean`](lean/SeqScoreCenter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruixiang Zhang ([arXiv:2612.02448](https://arxiv.org/abs/2612.02448), *Sequence-Level Score Centering Stabilizes Off-Policy LLM Reinforcement Learning*) study Sequence-Level Score Centering Stabilizes Off-Policy LLM Reinforcement Learning.

## Our Verified Contribution

1. **Universal score-centering invariance proving for any pair of sequence rewards `(r1, r2)` with exact mean `m` (`r1 + r2 = 2 * m`), centered advantages sum identically to zero (`(r1 - m) + (r2 - m) = 0`) and remain invariant under uniform reward shifts `c` (`(r1 + c) - (m + c) = r1 - m`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Off-Policy LLM RL Sequence-Level Score-Centering Exact Zero-Sum Identity) (Python `0/0/0`, `6d6c317920cca6cd`):** exact-Q/integer verification.
