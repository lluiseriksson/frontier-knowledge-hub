# Quarkonium and Heavy-Flavor Transport: Constructive Lean 4 Universal Lindblad Transport Rate Split proving quarkonium survival evolution magnitude `rTot` partitioned into QGP screening dissociation `rDiss` and thermal quark-pair regeneration `1 <= rReg` (`rDiss + rReg = rTot`) satisfies `rDiss < rTot` and `rTot - rDiss = rReg`.

- **Original Paper:** Xiaojun Yao, [arXiv:2611.40419](https://arxiv.org/abs/2611.40419)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b91c50fd620b1c29`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qonium_hf_trans.py`](src/verify_qonium_hf_trans.py), [`lean/QoniumHfTrans.lean`](lean/QoniumHfTrans.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaojun Yao ([arXiv:2611.40419](https://arxiv.org/abs/2611.40419), *Quarkonium and Heavy-Flavor Transport*) study Quarkonium and Heavy-Flavor Transport.

## Our Verified Contribution

1. **Universal Lindblad Transport Rate Split proving quarkonium survival evolution magnitude `rTot` partitioned into QGP screening dissociation `rDiss` and thermal quark-pair regeneration `1 <= rReg` (`rDiss + rReg = rTot`) satisfies `rDiss < rTot` and `rTot - rDiss = rReg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Heavy-Ion Quarkonium Open-Quantum-System Dissociation vs Regeneration Rate Split) (Python `0/0/0`, `b91c50fd620b1c29`):** exact-Q/integer verification.
