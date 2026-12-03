# Multi Surface Attack: An Agent Is Only as Safe as Its Weakest Surface: Constructive Lean 4 Universal Inductive Weakest-Surface Dominance (∀ a ∈ xs, a <= max xs) & Zero-Axiom Safety Refutation

- **Original Paper:** Md Touhidul Islam, Khan Thamid Hasan, Md Shah Imran Shovon, Alaena Jayden Flores, Mark Tehranipoor et al., [arXiv:2612.04309](https://arxiv.org/abs/2612.04309)
- **Date (UTC):** 2026-12-03T17:03:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5e79d90393c6f4c8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_agent_weakest_surface.py`](src/verify_agent_weakest_surface.py), [`lean/AgentWeakestSurface.lean`](lean/AgentWeakestSurface.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Md Touhidul Islam, Khan Thamid Hasan, Md Shah Imran Shovon, Alaena Jayden Flores, Mark Tehranipoor et al. ([arXiv:2612.04309](https://arxiv.org/abs/2612.04309), *Multi Surface Attack: An Agent Is Only as Safe as Its Weakest Surface*) evaluate nine LLM agent attack surfaces showing routing attacks to the weakest surface boosts ASR by up to 100% over baseline.

## Our Verified Contribution

1. **Universal Inductive Weakest-Surface Dominance (∀ a ∈ xs, a <= max xs) & Zero-Axiom Safety Refutation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 9-Surface Weakest-Link +100% ASR Audit (Python `0/0/0`, `5e79d90393c6f4c8`):** exact-Q/integer verification.
