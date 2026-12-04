# Queueing-Aware Learning for Multi-Price Dynamic Pricing: Constructive Lean 4 Universal congestion-pricing revenue ordering proving that at fixed arrival rate `lam`, a higher price tier `p_lo <= p_hi` yields exact instantaneous revenue-rate surplus `lam * (p_hi - p_lo)`

- **Original Paper:** Xinyun Chen, Guiyu Hong, Yunan Liu, [arXiv:2612.02534](https://arxiv.org/abs/2612.02534)
- **Date (UTC):** 2026-12-04T04:50:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`68bae730b3b128c1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_queue_dyn_pricing.py`](src/verify_queue_dyn_pricing.py), [`lean/QueueDynPricing.lean`](lean/QueueDynPricing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinyun Chen, Guiyu Hong, Yunan Liu ([arXiv:2612.02534](https://arxiv.org/abs/2612.02534), *Queueing-Aware Learning for Multi-Price Dynamic Pricing*) study Queueing-Aware Learning for Multi-Price Dynamic Pricing.

## Our Verified Contribution

1. **Universal congestion-pricing revenue ordering proving that at fixed arrival rate `lam`, a higher price tier `p_lo <= p_hi` yields exact instantaneous revenue-rate surplus `lam * (p_hi - p_lo)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Queueing-Aware Multi-Price Dynamic Pricing Revenue-Rate Monotonicity) (Python `0/0/0`, `68bae730b3b128c1`):** exact-Q/integer verification.
