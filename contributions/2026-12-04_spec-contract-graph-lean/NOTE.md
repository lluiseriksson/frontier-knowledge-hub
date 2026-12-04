# Managing Specification. Not code: A feasibility study of Graph -> Contract -> Code Deployment and Maintenance: Constructive Lean 4 Universal spec-leverage bound proving when each of `1 <= S` specification contracts generates `2 <= K` downstream code modules, maintaining specifications directly tracks strictly fewer artifacts than editing raw code (`S < S * K`)

- **Original Paper:** Henry Yeung, [arXiv:2612.01657](https://arxiv.org/abs/2612.01657)
- **Date (UTC):** 2026-12-04T09:44:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7c1b440390f4929a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spec_contract_graph.py`](src/verify_spec_contract_graph.py), [`lean/SpecContractGraph.lean`](lean/SpecContractGraph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Henry Yeung ([arXiv:2612.01657](https://arxiv.org/abs/2612.01657), *Managing Specification. Not code: A feasibility study of Graph -> Contract -> Code Deployment and Maintenance*) study Managing Specification. Not code: A feasibility study of Graph -> Contract -> Code Deployment and Maintenance.

## Our Verified Contribution

1. **Universal spec-leverage bound proving when each of `1 <= S` specification contracts generates `2 <= K` downstream code modules, maintaining specifications directly tracks strictly fewer artifacts than editing raw code (`S < S * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Graph-Contract-Code Specification-to-Artifact Fan-Out Bound) (Python `0/0/0`, `7c1b440390f4929a`):** exact-Q/integer verification.
