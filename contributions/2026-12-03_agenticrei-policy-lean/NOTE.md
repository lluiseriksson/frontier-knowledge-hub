# AgenticRei:A Holistic Security Framework for Agentic AI Systems: Constructive Lean 4 Universal contextual-authorization soundness proving context-gated authorization (`allow && ctxOk`) blocks every call with violated runtime precondition (`ctxOk = false => false`) even on allowlisted tools

- **Original Paper:** Shara Bhuiyan, Dhruv Padam Kumar, Lalana Kagal, Karuna P Joshi, Tim Finin, Anupam Joshi, [arXiv:2612.04095](https://arxiv.org/abs/2612.04095)
- **Date (UTC):** 2026-12-04T02:34:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`836207b95f943459`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_agenticrei_policy.py`](src/verify_agenticrei_policy.py), [`lean/AgenticreiPolicy.lean`](lean/AgenticreiPolicy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shara Bhuiyan, Dhruv Padam Kumar, Lalana Kagal, Karuna P Joshi, Tim Finin, Anupam Joshi ([arXiv:2612.04095](https://arxiv.org/abs/2612.04095), *AgenticRei:A Holistic Security Framework for Agentic AI Systems*) study AgenticRei:A Holistic Security Framework for Agentic AI Systems.

## Our Verified Contribution

1. **Universal contextual-authorization soundness proving context-gated authorization (`allow && ctxOk`) blocks every call with violated runtime precondition (`ctxOk = false => false`) even on allowlisted tools (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AgenticRei Context-Conditioned Tool Authorization Soundness) (Python `0/0/0`, `836207b95f943459`):** exact-Q/integer verification.
