# RectifyFlow: Plan Upfront, Rectify Selectively for Cost-Efficient Edge-Cloud Tool-Using Agents: Constructive Lean 4 Universal edge-cloud cost dominance proving handling `1 <= nEdge` tool calls on-edge at lower unit cost (`cEdge < cCloud`) strictly beats running all `nEdge + nCloud` calls in the cloud (`nEdge * cEdge + nCloud * cCloud < (nEdge + nCloud) * cCloud`)

- **Original Paper:** Weixiang Han, Linzhuang Zou, Yi Liu, Chenyang Si, Cong Wang, Caifeng Shan, [arXiv:2612.01860](https://arxiv.org/abs/2612.01860)
- **Date (UTC):** 2026-12-04T09:44:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f5f99f499dcb9c36`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rectifyflow_edge_cost.py`](src/verify_rectifyflow_edge_cost.py), [`lean/RectifyflowEdgeCost.lean`](lean/RectifyflowEdgeCost.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weixiang Han, Linzhuang Zou, Yi Liu, Chenyang Si, Cong Wang, Caifeng Shan ([arXiv:2612.01860](https://arxiv.org/abs/2612.01860), *RectifyFlow: Plan Upfront, Rectify Selectively for Cost-Efficient Edge-Cloud Tool-Using Agents*) study RectifyFlow: Plan Upfront, Rectify Selectively for Cost-Efficient Edge-Cloud Tool-Using Agents.

## Our Verified Contribution

1. **Universal edge-cloud cost dominance proving handling `1 <= nEdge` tool calls on-edge at lower unit cost (`cEdge < cCloud`) strictly beats running all `nEdge + nCloud` calls in the cloud (`nEdge * cEdge + nCloud * cCloud < (nEdge + nCloud) * cCloud`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RectifyFlow Selective Edge-Cloud Rectification Cost Dominance) (Python `0/0/0`, `f5f99f499dcb9c36`):** exact-Q/integer verification.
