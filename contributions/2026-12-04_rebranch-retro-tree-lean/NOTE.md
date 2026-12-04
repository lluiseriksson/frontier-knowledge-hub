# ReBranch: Self-Evolving Agents through Retrospective Branching: Constructive Lean 4 Universal branching-tree growth invariant proving spawning `k` retrospective child branches from an existing `V`-node agent tree (`1 <= V`) increases both vertices and edges identically (`(V + k) - 1 = (V - 1) + k`)

- **Original Paper:** Jie Deng, Dan Liu, Libo Zhang, [arXiv:2612.01870](https://arxiv.org/abs/2612.01870)
- **Date (UTC):** 2026-12-04T09:44:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`34964541cf1afc6c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rebranch_retro_tree.py`](src/verify_rebranch_retro_tree.py), [`lean/RebranchRetroTree.lean`](lean/RebranchRetroTree.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jie Deng, Dan Liu, Libo Zhang ([arXiv:2612.01870](https://arxiv.org/abs/2612.01870), *ReBranch: Self-Evolving Agents through Retrospective Branching*) study ReBranch: Self-Evolving Agents through Retrospective Branching.

## Our Verified Contribution

1. **Universal branching-tree growth invariant proving spawning `k` retrospective child branches from an existing `V`-node agent tree (`1 <= V`) increases both vertices and edges identically (`(V + k) - 1 = (V - 1) + k`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ReBranch Retrospective-Branching Tree Edge-Count Invariant) (Python `0/0/0`, `34964541cf1afc6c`):** exact-Q/integer verification.
