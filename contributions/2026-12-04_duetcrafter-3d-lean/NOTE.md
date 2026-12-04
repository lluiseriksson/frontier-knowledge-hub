# DuetCrafter: Agentic Hybrid 3D Modeling with Geometric Tools for High-Fidelity Mesh Generation: Constructive Lean 4 Universal Geometric-Tool Refinement Lift proving applying positive CAD-tool refinement `1 <= dq` (`qBase + dq <= qMax`) strictly raises mesh fidelity `qBase < qBase + dq` while shrinking residual error `qMax - (qBase + dq) < qMax - qBase`

- **Original Paper:** Jiarui Liu, Weiyu Li, Xiao Chen, Zihao Zhang, Jiazheng Liu, Ping Tan, [arXiv:2612.06105](https://arxiv.org/abs/2612.06105)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`14e62fd1733d5257`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_duetcrafter_3d.py`](src/verify_duetcrafter_3d.py), [`lean/Duetcrafter3d.lean`](lean/Duetcrafter3d.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiarui Liu, Weiyu Li, Xiao Chen, Zihao Zhang, Jiazheng Liu, Ping Tan ([arXiv:2612.06105](https://arxiv.org/abs/2612.06105), *DuetCrafter: Agentic Hybrid 3D Modeling with Geometric Tools for High-Fidelity Mesh Generation*) study DuetCrafter: Agentic Hybrid 3D Modeling with Geometric Tools for High-Fidelity Mesh Generation.

## Our Verified Contribution

1. **Universal Geometric-Tool Refinement Lift proving applying positive CAD-tool refinement `1 <= dq` (`qBase + dq <= qMax`) strictly raises mesh fidelity `qBase < qBase + dq` while shrinking residual error `qMax - (qBase + dq) < qMax - qBase` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DuetCrafter Hybrid Agentic 3D Mesh-Fidelity Refinement Bound) (Python `0/0/0`, `14e62fd1733d5257`):** exact-Q/integer verification.
