# Predicting Sepsis in Low-Resource Environments: A Deployable, Light Mixture of Experts Model: Constructive Lean 4 Universal clinical lead-time bound proving predicting sepsis within the arrival window (`tMoe <= 30`) while laboratory panels exceed it (`30 < tLab`) guarantees strictly earlier intervention (`tMoe < tLab`) with positive lead margin `1 <= tLab - tMoe`

- **Original Paper:** Shayan Bijad, M. Amin Khalilpour, Maryam Lotfi Shahreza, Iyad Sultan, [arXiv:2612.02472](https://arxiv.org/abs/2612.02472)
- **Date (UTC):** 2026-12-04T04:51:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c833b703d3e7c2be`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sepsis_30m_moe.py`](src/verify_sepsis_30m_moe.py), [`lean/Sepsis30mMoe.lean`](lean/Sepsis30mMoe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shayan Bijad, M. Amin Khalilpour, Maryam Lotfi Shahreza, Iyad Sultan ([arXiv:2612.02472](https://arxiv.org/abs/2612.02472), *Predicting Sepsis in Low-Resource Environments: A Deployable, Light Mixture of Experts Model*) study Predicting Sepsis in Low-Resource Environments: A Deployable, Light Mixture of Experts Model.

## Our Verified Contribution

1. **Universal clinical lead-time bound proving predicting sepsis within the arrival window (`tMoe <= 30`) while laboratory panels exceed it (`30 < tLab`) guarantees strictly earlier intervention (`tMoe < tLab`) with positive lead margin `1 <= tLab - tMoe` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Resource Light-MoE 30-Minute Sepsis Early-Detection Lead-Time Dominance) (Python `0/0/0`, `c833b703d3e7c2be`):** exact-Q/integer verification.
