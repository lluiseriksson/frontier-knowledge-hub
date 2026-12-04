# When Does Feedback Help? Evaluating Feedback for Iterative Refinement in Coding Agents: Constructive Lean 4 Universal iterative-refinement bound proving feedback improving solved tasks (`p0 < pK <= nTasks`) yields strictly positive refinement gain (`1 <= pK - p0`) bounded by initial unsolved headroom (`pK - p0 <= nTasks - p0`)

- **Original Paper:** Amin Banayeeanzade, Mengxuan Hu, Qingchuan Yang, Faisal Hamman, Zhiqi Huang, Sai Praneeth Karimireddy, [arXiv:2612.02313](https://arxiv.org/abs/2612.02313)
- **Date (UTC):** 2026-12-04T09:44:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`41b1ec24dc5dca2a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_coding_agent_fb.py`](src/verify_coding_agent_fb.py), [`lean/CodingAgentFb.lean`](lean/CodingAgentFb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amin Banayeeanzade, Mengxuan Hu, Qingchuan Yang, Faisal Hamman, Zhiqi Huang, Sai Praneeth Karimireddy ([arXiv:2612.02313](https://arxiv.org/abs/2612.02313), *When Does Feedback Help? Evaluating Feedback for Iterative Refinement in Coding Agents*) study When Does Feedback Help? Evaluating Feedback for Iterative Refinement in Coding Agents.

## Our Verified Contribution

1. **Universal iterative-refinement bound proving feedback improving solved tasks (`p0 < pK <= nTasks`) yields strictly positive refinement gain (`1 <= pK - p0`) bounded by initial unsolved headroom (`pK - p0 <= nTasks - p0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Coding-Agent Iterative-Feedback Pass-Rate Refinement Headroom Bound) (Python `0/0/0`, `41b1ec24dc5dca2a`):** exact-Q/integer verification.
