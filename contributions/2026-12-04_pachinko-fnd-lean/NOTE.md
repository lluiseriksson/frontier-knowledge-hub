# Pachinko: Inferring founder-level outcomes of biological interventions from aggregate counts: Constructive Lean 4 Universal Founder-Outcome Partition proving decomposing aggregate post-intervention progeny count `tot = resp + nonResp` with non-responding lineage progeny `1 <= nonResp` yields `resp < tot` and `tot - resp = nonResp`.

- **Original Paper:** Shuoshuo Wang, [arXiv:2611.39213](https://arxiv.org/abs/2611.39213)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`72e4a41190187ea3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pachinko_fnd.py`](src/verify_pachinko_fnd.py), [`lean/PachinkoFnd.lean`](lean/PachinkoFnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuoshuo Wang ([arXiv:2611.39213](https://arxiv.org/abs/2611.39213), *Pachinko: Inferring founder-level outcomes of biological interventions from aggregate counts*) study Pachinko: Inferring founder-level outcomes of biological interventions from aggregate counts.

## Our Verified Contribution

1. **Universal Founder-Outcome Partition proving decomposing aggregate post-intervention progeny count `tot = resp + nonResp` with non-responding lineage progeny `1 <= nonResp` yields `resp < tot` and `tot - resp = nonResp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pachinko Founder-Level Lineage Aggregate-Count Conservation Identity) (Python `0/0/0`, `72e4a41190187ea3`):** exact-Q/integer verification.
