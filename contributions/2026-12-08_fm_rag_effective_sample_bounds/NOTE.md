# FM-RAG Fusion: Globally Consistent Open-Vocabulary Hierarchical Spatial Memory for Online Robots (`arXiv:2612.11304`)

- **Cycle:** `#2186` | **Contrib:** `#18852` | **Sweep:** `#20638`
- **Opportunity ID:** `OPP-2026-12-08-20668`
- **Domain:** `Hierarchical Spatial Memory & Kish Sample Estimation (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_fm_rag_effective_sample_bounds.py`](./verify_fm_rag_effective_sample_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bb55191f976eb11855543127bf06b9627490835316e087a5287a0cb021d49954`
- **Lean 4.36.0 Module:** [`lean/FmRagEffectiveSampleBounds.lean`](./lean/FmRagEffectiveSampleBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Kish effective cluster sample bounds 1 <= N_eff <= M via Cauchy-Schwarz and convex semantic confidence fusion.

- Verified 3 exact-Q weighted cluster effective sample sizes and convex cosine-semantic fusion scores in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including kishGap2_eq_diff_sq, fuseLabel_le_scale, and kishSlack2_nonneg (ALL_ZERO_BAD)
