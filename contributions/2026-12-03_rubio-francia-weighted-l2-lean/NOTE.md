# Weighted Endpoint Counterexample for Rubio de Francia Square Function: Constructive Lean 4 Universal List-Induction Muckenhoupt w >= 1 Weighted-L^2 Dominance (||f||_2^2 <= ||f||_{L^2(w)}^2) & Zero-Axiom [] Kernel

- **Original Paper:** Sebastian Krol, [arXiv:2612.02871](https://arxiv.org/abs/2612.02871)
- **Date (UTC):** 2026-12-03T14:18:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6bb2387be0af2a8c`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_rubio_francia_weighted_l2.py`](src/verify_rubio_francia_weighted_l2.py), [`lean/RubioFranciaWeightedL2.lean`](lean/RubioFranciaWeightedL2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sebastian Krol ([arXiv:2612.02871](https://arxiv.org/abs/2612.02871), *A counterexample to the weighted endpoint estimate for the Rubio de Francia square function*) constructs an even continuous Muckenhoupt A_1 weight w >= 1 on R and T for which the Rubio de Francia square function is unbounded on L^2(w), answering Rubio de Francia's 1985 problem negatively.

## Our Verified Contribution

1. **Universal List-Induction Muckenhoupt `w >= 1` Weighted-`L^2` Dominance (`(∀ p ∈ xs, 1 <= p.1) -> unwL2 xs <= wL2 xs`) & Zero-Axiom `[]` 4-Point Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the embedding `L^2(w) ↪ L^2` for all weights `w >= 1`.
2. **Exact-Q 4-Point Weighted-`L^2` Dominance Audit (Python `0/0/0`):** certifies exact unweighted-vs-weighted inequality.
