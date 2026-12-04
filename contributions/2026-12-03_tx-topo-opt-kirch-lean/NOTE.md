# Transmission Topology Optimization: Recent Advances and Future Perspectives: Constructive Lean 4 Universal nodal DC-OPF conservation law proving bus injection balance `gen + inflow = load + outflow` implies exact net export equality `gen - load = outflow - inflow` on `Int`

- **Original Paper:** Zheyuan Liu, Tong Han, Yanbo Chen, Zhi Zhang, [arXiv:2612.01007](https://arxiv.org/abs/2612.01007)
- **Date (UTC):** 2026-12-04T07:17:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee07c895c1783106`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tx_topo_opt_kirch.py`](src/verify_tx_topo_opt_kirch.py), [`lean/TxTopoOptKirch.lean`](lean/TxTopoOptKirch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zheyuan Liu, Tong Han, Yanbo Chen, Zhi Zhang ([arXiv:2612.01007](https://arxiv.org/abs/2612.01007), *Transmission Topology Optimization: Recent Advances and Future Perspectives*) study Transmission Topology Optimization: Recent Advances and Future Perspectives.

## Our Verified Contribution

1. **Universal nodal DC-OPF conservation law proving bus injection balance `gen + inflow = load + outflow` implies exact net export equality `gen - load = outflow - inflow` on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Transmission Topology Optimization Nodal Kirchhoff Balance Law) (Python `0/0/0`, `ee07c895c1783106`):** exact-Q/integer verification.
