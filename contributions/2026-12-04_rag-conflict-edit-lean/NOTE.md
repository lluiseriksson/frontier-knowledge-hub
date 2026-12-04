# Mitigating Knowledge Conflicts in Retrieval-Augmented Generation via Inference-Time Representation Editing: Constructive Lean 4 Universal representation-edit resolution proving whenever an inference-time steering boost `d` exceeds the parametric-over-context logit deficit (`lPar - lCtx < d` with `lCtx < lPar`), the edited context logit strictly dominates stale parametric memory (`lPar < lCtx + d`)

- **Original Paper:** Dahyun Jung, Jaehyung Seo, Heuiseok Lim, [arXiv:2612.01132](https://arxiv.org/abs/2612.01132)
- **Date (UTC):** 2026-12-04T09:45:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cdaf7291e93004d8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rag_conflict_edit.py`](src/verify_rag_conflict_edit.py), [`lean/RagConflictEdit.lean`](lean/RagConflictEdit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dahyun Jung, Jaehyung Seo, Heuiseok Lim ([arXiv:2612.01132](https://arxiv.org/abs/2612.01132), *Mitigating Knowledge Conflicts in Retrieval-Augmented Generation via Inference-Time Representation Editing*) study Mitigating Knowledge Conflicts in Retrieval-Augmented Generation via Inference-Time Representation Editing.

## Our Verified Contribution

1. **Universal representation-edit resolution proving whenever an inference-time steering boost `d` exceeds the parametric-over-context logit deficit (`lPar - lCtx < d` with `lCtx < lPar`), the edited context logit strictly dominates stale parametric memory (`lPar < lCtx + d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RAG Knowledge-Conflict Inference-Time Representation-Edit Flip Criterion) (Python `0/0/0`, `cdaf7291e93004d8`):** exact-Q/integer verification.
