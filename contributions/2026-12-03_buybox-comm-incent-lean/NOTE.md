# Designing Information and Downstream Allocation: The Case of Amazon's Buy Box: Constructive Lean 4 Universal commission-incentive monotonicity proving that under fixed demand `q` and ad-valorem rate `r`, recommended price `p_rec >= p_low` weakly increases platform commission by exact increment `r * q * (p_rec - p_low)`

- **Original Paper:** Luhua Yang, Thibaut Horel, Munther A. Dahleh, [arXiv:2612.03200](https://arxiv.org/abs/2612.03200)
- **Date (UTC):** 2026-12-04T02:34:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b0825e9f65564046`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_buybox_comm_incent.py`](src/verify_buybox_comm_incent.py), [`lean/BuyboxCommIncent.lean`](lean/BuyboxCommIncent.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luhua Yang, Thibaut Horel, Munther A. Dahleh ([arXiv:2612.03200](https://arxiv.org/abs/2612.03200), *Designing Information and Downstream Allocation: The Case of Amazon's Buy Box*) study Designing Information and Downstream Allocation: The Case of Amazon's Buy Box.

## Our Verified Contribution

1. **Universal commission-incentive monotonicity proving that under fixed demand `q` and ad-valorem rate `r`, recommended price `p_rec >= p_low` weakly increases platform commission by exact increment `r * q * (p_rec - p_low)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Buy-Box Platform Commission Revenue Price-Recommendation Monotonicity) (Python `0/0/0`, `b0825e9f65564046`):** exact-Q/integer verification.
