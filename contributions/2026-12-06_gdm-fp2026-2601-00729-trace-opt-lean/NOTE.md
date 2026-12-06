# formal-papers-2026: Unified Trace-Optimization Multidimensionality Reduction (Constructive Lean 4.36.0 Trace Split)

- **Original Source:** Google DeepMind (formalizing El Guide-Jbilou-Reichel et al.), [github:google-deepmind/formal-papers-2026/2601.00729](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00729)
- **Date (UTC):** 2026-12-06T10:50:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f83b32fe348845dc`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_trace_opt_multidim.py`](src/verify_gdm_trace_opt_multidim.py), [`lean/GdmTraceOptMultidim.lean`](lean/GdmTraceOptMultidim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00729](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00729)) formalizes El Guide, El Ichi, Jbilou, Reichel, and Alqahtani's unified trace-optimization multidimensionality reduction in Lean 4.

## Our Verified Contribution

1. **Universal Tensor-Trace Variance Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Multilinear Trace-Reduction Audit (Python `0/0/0`, `f83b32fe348845dc`):** exact-Q/integer verification.
