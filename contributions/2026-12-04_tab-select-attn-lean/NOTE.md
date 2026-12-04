# Tabular Selective Attention: Constructive Lean 4 Universal selective-column attention speedup proving attending to a sparse feature subset (`kSel < dAll`) strictly lowers attention operations across `1 <= R` table rows (`R * kSel < R * dAll`)

- **Original Paper:** Rohith Saai Pemmasani Prabakaran, Daniel De Dios Allegue, Nour Shaheen, David Holzmüller, Madelon Hulsebos, [arXiv:2612.02222](https://arxiv.org/abs/2612.02222)
- **Date (UTC):** 2026-12-04T09:44:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6bf7f9586c0119e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tab_select_attn.py`](src/verify_tab_select_attn.py), [`lean/TabSelectAttn.lean`](lean/TabSelectAttn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rohith Saai Pemmasani Prabakaran, Daniel De Dios Allegue, Nour Shaheen, David Holzmüller, Madelon Hulsebos ([arXiv:2612.02222](https://arxiv.org/abs/2612.02222), *Tabular Selective Attention*) study Tabular Selective Attention.

## Our Verified Contribution

1. **Universal selective-column attention speedup proving attending to a sparse feature subset (`kSel < dAll`) strictly lowers attention operations across `1 <= R` table rows (`R * kSel < R * dAll`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tabular Selective-Attention Feature-Subset Compute Dominance) (Python `0/0/0`, `6bf7f9586c0119e8`):** exact-Q/integer verification.
