# Closed-loop discovery of fluorinated electrolyte additives for high-voltage lithium-metal batteries with expert-guided large language models: Constructive Lean 4 Universal Stripping-Plating Coulombic Balance proving plated lithium `tot = strip + sei` with irreversible SEI loss `1 <= sei` strictly bounds recovered stripping capacity `strip < tot` with `tot - strip = sei`.

- **Original Paper:** Haoxiang Yin, Liwen Zhang, Gang Wu et al., [arXiv:2611.40689](https://arxiv.org/abs/2611.40689)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1d40f0a287b20b68`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fluor_lmb_llm.py`](src/verify_fluor_lmb_llm.py), [`lean/FluorLmbLlm.lean`](lean/FluorLmbLlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoxiang Yin, Liwen Zhang, Gang Wu et al. ([arXiv:2611.40689](https://arxiv.org/abs/2611.40689), *Closed-loop discovery of fluorinated electrolyte additives for high-voltage lithium-metal batteries with expert-guided large language models*) study Closed-loop discovery of fluorinated electrolyte additives for high-voltage lithium-metal batteries with expert-guided large language models.

## Our Verified Contribution

1. **Universal Stripping-Plating Coulombic Balance proving plated lithium `tot = strip + sei` with irreversible SEI loss `1 <= sei` strictly bounds recovered stripping capacity `strip < tot` with `tot - strip = sei`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fluorinated Lithium-Metal Battery Coulombic-Efficiency Capacity-Loss Conservation) (Python `0/0/0`, `1d40f0a287b20b68`):** exact-Q/integer verification.
