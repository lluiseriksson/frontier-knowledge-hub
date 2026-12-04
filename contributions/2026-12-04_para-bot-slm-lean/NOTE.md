# Heard but Not Spoken: Locating and Mitigating the Paralinguistic Bottleneck in Spoken Language Models with Warning-Elicited Preference Training: Constructive Lean 4 Universal Preference-Margin Expansion proving raising preferred paralinguistic reward (`w0 <= w1`) while suppressing dispreferred response (`l1 <= l0`, `l0 <= w0`) widens margin `w0 - l0 <= w1 - l1` by exact `(w1 - w0) + (l0 - l1)`

- **Original Paper:** Hsiao-Ying Huang, Abdelrahman Mohamed, Hung-yi Lee, [arXiv:2612.05670](https://arxiv.org/abs/2612.05670)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dc55400adb883f27`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_para_bot_slm.py`](src/verify_para_bot_slm.py), [`lean/ParaBotSlm.lean`](lean/ParaBotSlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hsiao-Ying Huang, Abdelrahman Mohamed, Hung-yi Lee ([arXiv:2612.05670](https://arxiv.org/abs/2612.05670), *Heard but Not Spoken: Locating and Mitigating the Paralinguistic Bottleneck in Spoken Language Models with Warning-Elicited Preference Training*) study Heard but Not Spoken: Locating and Mitigating the Paralinguistic Bottleneck in Spoken Language Models with Warning-Elicited Preference Training.

## Our Verified Contribution

1. **Universal Preference-Margin Expansion proving raising preferred paralinguistic reward (`w0 <= w1`) while suppressing dispreferred response (`l1 <= l0`, `l0 <= w0`) widens margin `w0 - l0 <= w1 - l1` by exact `(w1 - w0) + (l0 - l1)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Paralinguistic SLM Warning-Elicited Preference-Margin Widening) (Python `0/0/0`, `dc55400adb883f27`):** exact-Q/integer verification.
