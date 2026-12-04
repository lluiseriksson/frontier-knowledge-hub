# Generative Multi-Label Image Classification Using a Fixed-Routing Mixture of Experts: Constructive Lean 4 Universal Balanced Fixed-Routing Bound proving partitioning `L = e * c` classes deterministically across `e >= 1` experts (`c` classes per expert) eliminates routing collapse and bounds single-expert load `c <= L`

- **Original Paper:** Heng Tian, [arXiv:2612.05171](https://arxiv.org/abs/2612.05171)
- **Date (UTC):** 2026-12-04T19:00:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`83fef3fbf4abf425`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fixroute_moe_ml.py`](src/verify_fixroute_moe_ml.py), [`lean/FixrouteMoeMl.lean`](lean/FixrouteMoeMl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Heng Tian ([arXiv:2612.05171](https://arxiv.org/abs/2612.05171), *Generative Multi-Label Image Classification Using a Fixed-Routing Mixture of Experts*) study Generative Multi-Label Image Classification Using a Fixed-Routing Mixture of Experts.

## Our Verified Contribution

1. **Universal Balanced Fixed-Routing Bound proving partitioning `L = e * c` classes deterministically across `e >= 1` experts (`c` classes per expert) eliminates routing collapse and bounds single-expert load `c <= L` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fixed-Routing MoE Multi-Label Zero-Imbalance Load Partition Bound) (Python `0/0/0`, `83fef3fbf4abf425`):** exact-Q/integer verification.
