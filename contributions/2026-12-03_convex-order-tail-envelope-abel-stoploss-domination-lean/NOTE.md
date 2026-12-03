# Convex Order Under a Tail Envelope: Constructive Lean 4 Universal Tail-Envelope Stop-Loss Domination, Discrete Abel Layer-Cake Identity & Zero-Axiom [] Sub-Gaussian Extremal Kernel

- **Original Paper:** El Mahdi Khribch & Badr-Eddine Cherief-Abdellatif, [arXiv:2612.04017](https://arxiv.org/abs/2612.04017)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4a5bf4ab018776ac`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_convex_order_tail_envelope.py`](src/verify_convex_order_tail_envelope.py), [`lean/ConvexOrderTailEnvelope.lean`](lean/ConvexOrderTailEnvelope.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

El Mahdi Khribch and Badr-Eddine Cherief-Abdellatif ([arXiv:2612.04017](https://arxiv.org/abs/2612.04017), *Convex order under a tail envelope*) identify the extremal dominating law in the convex order for the class of random variables obeying an arbitrary two-sided tail envelope.

## Our Verified Contribution

1. **Universal Tail-Envelope Stop-Loss Domination, Discrete Abel Layer-Cake Identity & Zero-Axiom `[]` Extremal Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal pointwise tail domination `gx <= gy => sumList gx <= sumList gy` (certifying `E[(X - t)_+] <= E[(Y* - t)_+]` for all `t`); (b) universal discrete Abel summation / layer-cake identity `sum_{k=0}^M k * p(k) = sum_{j=1}^M sum_{k=j}^M p(k)` by induction on `M`; and (c) **ZERO-AXIOM `[]`** exact cleared-integer sub-Gaussian extremal-law domination kernel.
2. **48-Loss Exact Rational Stop-Loss & Convex-Order Domination Audit (Python `0/0/0`):** Verifies exact Abel stop-loss identities and `E[phi(X)] <= E[phi(Y*)]` across 2 tail envelopes, 4 dominated laws each, and 6 convex losses.
