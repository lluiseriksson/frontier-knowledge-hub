# VALAA: Learning When to Trust Annotations in LLM-based Active Learning for Information Extraction: Constructive Lean 4 Universal Selective-Trust Audit Reduction proving safely accepting `1 <= kAuto <= nTot` verified LLM annotations strictly lowers human annotation load `nTot - kAuto < nTot` while conserving total labeled corpus `(nTot - kAuto) + kAuto = nTot`

- **Original Paper:** Salim Abdou Daoura, Sondes Bannour Souihi, Romaric Besançon, Olivier Ferret, [arXiv:2612.05780](https://arxiv.org/abs/2612.05780)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e52373dc7fdd70c9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_valaa_llm_al.py`](src/verify_valaa_llm_al.py), [`lean/ValaaLlmAl.lean`](lean/ValaaLlmAl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Salim Abdou Daoura, Sondes Bannour Souihi, Romaric Besançon, Olivier Ferret ([arXiv:2612.05780](https://arxiv.org/abs/2612.05780), *VALAA: Learning When to Trust Annotations in LLM-based Active Learning for Information Extraction*) study VALAA: Learning When to Trust Annotations in LLM-based Active Learning for Information Extraction.

## Our Verified Contribution

1. **Universal Selective-Trust Audit Reduction proving safely accepting `1 <= kAuto <= nTot` verified LLM annotations strictly lowers human annotation load `nTot - kAuto < nTot` while conserving total labeled corpus `(nTot - kAuto) + kAuto = nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VALAA Selective LLM-Annotation Trust Human-Effort Savings) (Python `0/0/0`, `e52373dc7fdd70c9`):** exact-Q/integer verification.
