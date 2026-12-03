# Faster Maximum Clique in Unit Disk Graphs Without the Disk Model: Constructive Lean 4 Universal Cleared-Exponent Complexity Dominance n^7 < n^9 < n^12 < n^15

- **Original Paper:** Guilherme D. da Fonseca, Celina M. H. de Figueiredo, Vinicius G. Pereira de Sa, [arXiv:2612.02835](https://arxiv.org/abs/2612.02835)
- **Date (UTC):** 2026-12-03T17:02:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e64564e87179a27c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_udg_max_clique_exp.py`](src/verify_udg_max_clique_exp.py), [`lean/UdgMaxCliqueExp.lean`](lean/UdgMaxCliqueExp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guilherme D. da Fonseca, Celina M. H. de Figueiredo, Vinicius G. Pereira de Sa ([arXiv:2612.02835](https://arxiv.org/abs/2612.02835), *Faster Maximum Clique in Unit Disk Graphs Without the Disk Model*) give robust model-free UDG maximum-clique algorithms in O(n^(3+o(1))) deterministic and O(n^(7/3+o(1))) Monte Carlo time.

## Our Verified Contribution

1. **Universal Cleared-Exponent Complexity Dominance n^7 < n^9 < n^12 < n^15 (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Complexity Progression 7/3 < 3 < 4 < 5 Audit (Python `0/0/0`, `e64564e87179a27c`):** exact-Q/integer verification.
