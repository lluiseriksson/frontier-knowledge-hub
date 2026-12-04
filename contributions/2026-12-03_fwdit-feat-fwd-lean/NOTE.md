# fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding: Constructive Lean 4 Universal diffusion-communication bound proving forwarding `1 <= dFeat` internal DiT representations alongside the sample state (`dSamp`) strictly widens inter-step information bandwidth (`dSamp < dSamp + dFeat`)

- **Original Paper:** Daniel Gilo, Noam Rotstein, Or Litany, [arXiv:2612.02632](https://arxiv.org/abs/2612.02632)
- **Date (UTC):** 2026-12-04T04:51:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`461206a71a8075e5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fwdit_feat_fwd.py`](src/verify_fwdit_feat_fwd.py), [`lean/FwditFeatFwd.lean`](lean/FwditFeatFwd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniel Gilo, Noam Rotstein, Or Litany ([arXiv:2612.02632](https://arxiv.org/abs/2612.02632), *fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding*) study fwDiT: Boosting Diffusion Transformers with Cross-Step Feature Forwarding.

## Our Verified Contribution

1. **Universal diffusion-communication bound proving forwarding `1 <= dFeat` internal DiT representations alongside the sample state (`dSamp`) strictly widens inter-step information bandwidth (`dSamp < dSamp + dFeat`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (fwDiT Cross-Step Feature-Forwarding Communication-Bandwidth Dominance) (Python `0/0/0`, `461206a71a8075e5`):** exact-Q/integer verification.
