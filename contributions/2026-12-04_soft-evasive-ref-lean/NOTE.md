# Investigating Soft Evasive Refusal in LLMs: Distractors Push Models Toward a Steerable Direction: Constructive Lean 4 Universal refusal-taxonomy partition proving direct answers, soft evasive refusals, and hard refusals (`nAns + nSoft + nHard = nTot`) bound each category (`nAns <= nTot ∧ nSoft <= nTot ∧ nHard <= nTot`)

- **Original Paper:** Jiaojiao Han, Sheldon Yu, Mingyu Jin, Wujiang Xu, Julian McAuley, [arXiv:2612.02348](https://arxiv.org/abs/2612.02348)
- **Date (UTC):** 2026-12-04T09:44:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c04bfbc8fd5378bf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_soft_evasive_ref.py`](src/verify_soft_evasive_ref.py), [`lean/SoftEvasiveRef.lean`](lean/SoftEvasiveRef.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiaojiao Han, Sheldon Yu, Mingyu Jin, Wujiang Xu, Julian McAuley ([arXiv:2612.02348](https://arxiv.org/abs/2612.02348), *Investigating Soft Evasive Refusal in LLMs: Distractors Push Models Toward a Steerable Direction*) study Investigating Soft Evasive Refusal in LLMs: Distractors Push Models Toward a Steerable Direction.

## Our Verified Contribution

1. **Universal refusal-taxonomy partition proving direct answers, soft evasive refusals, and hard refusals (`nAns + nSoft + nHard = nTot`) bound each category (`nAns <= nTot ∧ nSoft <= nTot ∧ nHard <= nTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LLM Soft Evasive-Refusal Three-Way Response-Partition Conservation) (Python `0/0/0`, `c04bfbc8fd5378bf`):** exact-Q/integer verification.
