# Delivered Sooner: Learned Brevity Travels With a Reasoning Model's Feed-Forward Weights: Constructive Lean 4 Universal brevity-steering speedup proving reducing per-query reasoning trace length (`lBrief < lVerb`) across `1 <= Q` prompts strictly cuts total generated tokens (`Q * lBrief < Q * lVerb`)

- **Original Paper:** Alexander Boesgaard Lorup, [arXiv:2612.01699](https://arxiv.org/abs/2612.01699)
- **Date (UTC):** 2026-12-04T09:44:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1f9348fe2bde0880`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_brevity_ffn_tok_save.py`](src/verify_brevity_ffn_tok_save.py), [`lean/BrevityFfnTokSave.lean`](lean/BrevityFfnTokSave.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Boesgaard Lorup ([arXiv:2612.01699](https://arxiv.org/abs/2612.01699), *Delivered Sooner: Learned Brevity Travels With a Reasoning Model's Feed-Forward Weights*) study Delivered Sooner: Learned Brevity Travels With a Reasoning Model's Feed-Forward Weights.

## Our Verified Contribution

1. **Universal brevity-steering speedup proving reducing per-query reasoning trace length (`lBrief < lVerb`) across `1 <= Q` prompts strictly cuts total generated tokens (`Q * lBrief < Q * lVerb`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Learned-Brevity FFN Reasoning-Token Savings Dominance) (Python `0/0/0`, `1f9348fe2bde0880`):** exact-Q/integer verification.
