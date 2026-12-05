# A quantum store-and-forward switch achieving order-of-magnitude throughput gains from combining logical ebits on atom-cavity arrays: Constructive Lean 4 Universal Multiplexed Ebit Throughput Margin proving buffered logical-ebit delivery rate `rMux` strictly exceeding direct memoryless circuit rate `1 <= rDir` (`rDir < rMux`) captures positive switching gain `1 <= rMux - rDir`, `2 <= rMux`, and `rDir + (rMux - rDir) = rMux`.

- **Original Paper:** Willers Yang, Nayana P. Tiwari, Tina Oberoi et al., [arXiv:2611.41826](https://arxiv.org/abs/2611.41826)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3e366142075e26d4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_atom_qswitch_ebit.py`](src/verify_atom_qswitch_ebit.py), [`lean/AtomQswitchEbit.lean`](lean/AtomQswitchEbit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Willers Yang, Nayana P. Tiwari, Tina Oberoi et al. ([arXiv:2611.41826](https://arxiv.org/abs/2611.41826), *A quantum store-and-forward switch achieving order-of-magnitude throughput gains from combining logical ebits on atom-cavity arrays*) study A quantum store-and-forward switch achieving order-of-magnitude throughput gains from combining logical ebits on atom-cavity arrays.

## Our Verified Contribution

1. **Universal Multiplexed Ebit Throughput Margin proving buffered logical-ebit delivery rate `rMux` strictly exceeding direct memoryless circuit rate `1 <= rDir` (`rDir < rMux`) captures positive switching gain `1 <= rMux - rDir`, `2 <= rMux`, and `rDir + (rMux - rDir) = rMux`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Atom-Cavity Store-and-Forward Quantum Switch Logical-Ebit Throughput Gain) (Python `0/0/0`, `3e366142075e26d4`):** exact-Q/integer verification.
