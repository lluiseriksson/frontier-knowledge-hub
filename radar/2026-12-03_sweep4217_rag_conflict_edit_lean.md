# Sweep #4217 — Mitigating Knowledge Conflicts in Retrieval-Augmented Generation via Inference-Time Representation Editing: Constructive Lean 4 Universal representation-edit resolution proving whenever an inference-time steering boost `d` exceeds the parametric-over-context logit deficit (`lPar - lCtx < d` with `lCtx < lPar`), the edited context logit strictly dominates stale parametric memory (`lPar < lCtx + d`) (`arXiv:2612.01132`)

- **Date (UTC):** 2026-12-04T09:45:39Z
- **Original author(s):** Dahyun Jung, Jaehyung Seo, Heuiseok Lim ([arXiv:2612.01132](https://arxiv.org/abs/2612.01132))
- **Contribution:** `contributions/2026-12-04_rag-conflict-edit-lean` (#4117)
- **Verification:** Python `0/0/0` (`cdaf7291e93004d8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal representation-edit resolution proving whenever an inference-time steering boost `d` exceeds the parametric-over-context logit deficit (`lPar - lCtx < d` with `lCtx < lPar`), the edited context logit strictly dominates stale parametric memory (`lPar < lCtx + d`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RAG Knowledge-Conflict Inference-Time Representation-Edit Flip Criterion) (`0/0/0`):** exact arithmetic audit (`cdaf7291e93004d8`).
