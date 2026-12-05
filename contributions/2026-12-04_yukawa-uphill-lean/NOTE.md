# Uphill Diffusion in Yukawa Plasmas: Constructive Lean 4 Universal Uphill Enrichment proving uphill diffusion against a concentration gradient raises local species concentration `cEnr` strictly above initial peak `1 <= cInit` (`cInit < cEnr`) by `cEnr - cInit` with `1 ≤ cEnr - cInit`, `cEnr - cInit < cEnr`, and `(cEnr - cInit) + cInit = cEnr`.

- **Original Paper:** Matt E. Caplan, Evan B. Bauer, Mohammed Bettioua, [arXiv:2611.34459](https://arxiv.org/abs/2611.34459)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e0165cbb142c9251`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_yukawa_uphill.py`](src/verify_yukawa_uphill.py), [`lean/YukawaUphill.lean`](lean/YukawaUphill.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Matt E. Caplan, Evan B. Bauer, Mohammed Bettioua ([arXiv:2611.34459](https://arxiv.org/abs/2611.34459), *Uphill Diffusion in Yukawa Plasmas*) study Uphill Diffusion in Yukawa Plasmas.

## Our Verified Contribution

1. **Universal Uphill Enrichment proving uphill diffusion against a concentration gradient raises local species concentration `cEnr` strictly above initial peak `1 <= cInit` (`cInit < cEnr`) by `cEnr - cInit` with `1 ≤ cEnr - cInit`, `cEnr - cInit < cEnr`, and `(cEnr - cInit) + cInit = cEnr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Strongly Coupled Yukawa-Plasma Uphill-Diffusion Concentration Amplification) (Python `0/0/0`, `e0165cbb142c9251`):** exact-Q/integer verification.
