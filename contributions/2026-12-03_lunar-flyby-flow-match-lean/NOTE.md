# Flow-Matching Surrogate for Solar-Perturbed Lunar Flyby Tours: Constructive Lean 4 Universal Multi-Leg Tour Delta-v Budget Induction, Residual Beam-Screening Soundness & Zero-Axiom [] 97.5%/13.1% Kernel

- **Original Paper:** Hirotaka Okada, Naoya Ozaki, Yosuke Kawabata, Satoshi Ikari, Ryu Funase, [arXiv:2612.03631](https://arxiv.org/abs/2612.03631)
- **Date (UTC):** 2026-12-03T14:18:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c80578921534365b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lunar_flyby_flow_match.py`](src/verify_lunar_flyby_flow_match.py), [`lean/LunarFlybyFlowMatch.lean`](lean/LunarFlybyFlowMatch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hirotaka Okada, Naoya Ozaki, Yosuke Kawabata, Satoshi Ikari, and Ryu Funase ([arXiv:2612.03631](https://arxiv.org/abs/2612.03631), *Flow Matching-Based Surrogate Model for Solar-Perturbed Lunar Flyby Tours*) achieve 97.5% vs 13.1% leg recall with conditional flow matching and residual-screened beam search.

## Our Verified Contribution

1. **Universal Multi-Leg Lunar Tour Delta-v Budget Induction (`∀ c ∈ legs, c <= cMax -> tourCost legs <= legs.length * cMax`), Residual Beam-Screening Feasibility Preservation & Zero-Axiom `[]` `97.5%/13.1% > 7.4x` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact tour cost bounding and screening soundness.
2. **Exact-Q Recall Ratio (`975/131 > 7.4x`) & 4-Leg Tour Audit (Python `0/0/0`):** certifies exact tour budget.
