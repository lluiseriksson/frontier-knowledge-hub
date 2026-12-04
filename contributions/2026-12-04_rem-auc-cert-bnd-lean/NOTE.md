# Certifying Remaining AUC with Selective Verification: Constructive Lean 4 Universal remaining-AUC pair bound proving whenever concordant positive-negative pairs `c` do not exceed total remaining pairs `P * N`, concordant plus discordant pairs exactly conserve `c + (P * N - c) = P * N`

- **Original Paper:** Peida Li, [arXiv:2612.01729](https://arxiv.org/abs/2612.01729)
- **Date (UTC):** 2026-12-04T09:44:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`52f45e64a47ac4b1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rem_auc_cert_bnd.py`](src/verify_rem_auc_cert_bnd.py), [`lean/RemAucCertBnd.lean`](lean/RemAucCertBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peida Li ([arXiv:2612.01729](https://arxiv.org/abs/2612.01729), *Certifying Remaining AUC with Selective Verification*) study Certifying Remaining AUC with Selective Verification.

## Our Verified Contribution

1. **Universal remaining-AUC pair bound proving whenever concordant positive-negative pairs `c` do not exceed total remaining pairs `P * N`, concordant plus discordant pairs exactly conserve `c + (P * N - c) = P * N` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Selective-Verification Remaining-AUC Concordant-Pair Conservation) (Python `0/0/0`, `52f45e64a47ac4b1`):** exact-Q/integer verification.
