# Simplicity, Efficiency & Equal Treatment in Random Assignment: Constructive Lean 4 Universal 2x2 Birkhoff-von Neumann Bistochastic Decomposition, Pairwise-Efficiency Strict Swap Gain & Zero-Axiom [] 3-Agent RSD Equal-Treatment Kernel

- **Original Paper:** Masaki Miyashita, Yuta Nakamura, Noriaki Okamoto, [arXiv:2612.03045](https://arxiv.org/abs/2612.03045)
- **Date (UTC):** 2026-12-03T11:43:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5a4b205ce7f41a8c`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_random_assignment_birkhoff_efficiency.py`](src/verify_random_assignment_birkhoff_efficiency.py), [`lean/RandomAssignmentBirkhoffEfficiency.lean`](lean/RandomAssignmentBirkhoffEfficiency.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Masaki Miyashita, Yuta Nakamura, and Noriaki Okamoto ([arXiv:2612.03045](https://arxiv.org/abs/2612.03045), *Simplicity, Efficiency, and Equal Treatment in Random Assignment*) characterize pairwise efficiency, simplicity, and equal treatment of equals in random assignment of indivisible objects.

## Our Verified Contribution

1. **Universal `2x2` Birkhoff-von Neumann Bistochastic Decomposition `[[p, D-p], [D-p, p]] = p*I + (D-p)*P_swap`, Universal Pairwise-Efficiency Strict Mutual-Swap Welfare Gain (`u11 + u22 < u12 + u21`) & Zero-Axiom `[]` 3-Agent RSD Equal-Treatment Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively bistochastic lottery decomposition and pairwise-swap dominance.
2. **`2x2` Birkhoff Decomposition, Exhaustive `3! = 6` RSD Equal-Treatment-of-Equals (`1/3` All Entries) & Pairwise-Swap Audit (Python `0/0/0`):** certifies exact random-assignment fairness and efficiency.
