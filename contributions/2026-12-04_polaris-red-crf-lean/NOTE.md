# Polaris-Mist: Enterprise Semantic Redaction via Unmasked Bidirectional LLMs and Punctuation-Isolated CRFs: Constructive Lean 4 Universal PII-Redaction Token Partition proving nonzero redacted tokens `nRed >= 1` with `nRed + nKept = nTok` strictly reduce exposed token count `nKept < nTok`

- **Original Paper:** Jinyuan Liu, Zhicheng Zhao, Xinyi Han, Ziwen Ma, [arXiv:2612.00074](https://arxiv.org/abs/2612.00074)
- **Date (UTC):** 2026-12-04T12:06:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6a78a42ea9fe6f8a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_polaris_red_crf.py`](src/verify_polaris_red_crf.py), [`lean/PolarisRedCrf.lean`](lean/PolarisRedCrf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinyuan Liu, Zhicheng Zhao, Xinyi Han, Ziwen Ma ([arXiv:2612.00074](https://arxiv.org/abs/2612.00074), *Polaris-Mist: Enterprise Semantic Redaction via Unmasked Bidirectional LLMs and Punctuation-Isolated CRFs*) study Polaris-Mist: Enterprise Semantic Redaction via Unmasked Bidirectional LLMs and Punctuation-Isolated CRFs.

## Our Verified Contribution

1. **Universal PII-Redaction Token Partition proving nonzero redacted tokens `nRed >= 1` with `nRed + nKept = nTok` strictly reduce exposed token count `nKept < nTok` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Polaris-Mist Semantic Redaction Token Conservation Bound) (Python `0/0/0`, `6a78a42ea9fe6f8a`):** exact-Q/integer verification.
