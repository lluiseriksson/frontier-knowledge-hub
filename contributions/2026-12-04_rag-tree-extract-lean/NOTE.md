# Tree-Constrained Adaptive Coverage Search for Knowledge Extraction Attacks against Retrieval-Augmented Generation: Constructive Lean 4 Universal extraction-coverage bound proving discovering `1 <= g` new non-duplicate corpus chunks within total KB size `N` (`c + g <= N`) strictly lowers remaining unextracted corpus (`N - (c + g) < N - c`)

- **Original Paper:** Wenyun Li, Guiping Cao, Xiangyuan Lan, Zheng Zhang, [arXiv:2612.00801](https://arxiv.org/abs/2612.00801)
- **Date (UTC):** 2026-12-04T12:05:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a7d860393c181cc6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rag_tree_extract.py`](src/verify_rag_tree_extract.py), [`lean/RagTreeExtract.lean`](lean/RagTreeExtract.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenyun Li, Guiping Cao, Xiangyuan Lan, Zheng Zhang ([arXiv:2612.00801](https://arxiv.org/abs/2612.00801), *Tree-Constrained Adaptive Coverage Search for Knowledge Extraction Attacks against Retrieval-Augmented Generation*) study Tree-Constrained Adaptive Coverage Search for Knowledge Extraction Attacks against Retrieval-Augmented Generation.

## Our Verified Contribution

1. **Universal extraction-coverage bound proving discovering `1 <= g` new non-duplicate corpus chunks within total KB size `N` (`c + g <= N`) strictly lowers remaining unextracted corpus (`N - (c + g) < N - c`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RAG Tree-Constrained Adaptive Extraction Coverage Monotonicity) (Python `0/0/0`, `a7d860393c181cc6`):** exact-Q/integer verification.
