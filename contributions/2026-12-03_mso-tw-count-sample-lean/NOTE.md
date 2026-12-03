# Exact Counting & Sampling of Bounded-Treewidth MSO Graphs: Constructive Lean 4 Universal List-Induction Weighted Partition-Function Nonnegativity, Exact Sampling Probability Bound (w <= Z) & Zero-Axiom [] Cayley/Gibbs Kernel

- **Original Paper:** Kuncheng Zou, Yuanhong Wang, Yi Chang, Yuyi Wang, Ondrej Kuzelka, [arXiv:2612.00871](https://arxiv.org/abs/2612.00871)
- **Date (UTC):** 2026-12-03T15:43:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`61ba987a4b9ff4d9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mso_tw_count_sample.py`](src/verify_mso_tw_count_sample.py), [`lean/MsoTwCountSample.lean`](lean/MsoTwCountSample.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kuncheng Zou, Yuanhong Wang, Yi Chang, Yuyi Wang, and Ondrej Kuzelka ([arXiv:2612.00871](https://arxiv.org/abs/2612.00871), *Exact Counting and Sampling of Labeled Graphs of Bounded Treewidth with MSO Properties*) give polynomial-time fixed-treewidth algorithms for exact weighted counting and proportional sampling of MSO_2-constrained graphs.

## Our Verified Contribution

1. **Universal List-Induction Partition-Function Nonnegativity (`0 <= Z`) & Individual Sampling-Probability Bound (`w ∈ ws -> w <= Z`) + Zero-Axiom `[]` Cayley/Gibbs Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact distribution well-posedness for arbitrary nonnegative graph weights.
2. **Exact-Q Cayley Tree-Count & Weighted Distribution Audit (Python `0/0/0`):** verifies `n^(n-2)` for `n=2..5` and exact `sum(p) = 1`.
