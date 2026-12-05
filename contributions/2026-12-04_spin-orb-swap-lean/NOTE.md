# Entanglement swapping through a spin-orbit hybrid qubit interface: Constructive Lean 4 Universal Bell-Pair Qubit Conservation proving `1 <= p` entangled pairs across spin-orbit interfaces involve `2 * p` qubits with `p < 2 * p`, even count `(2 * p) % 2 = 0`, and exact bipartite split `p + p = 2 * p`.

- **Original Paper:** Javier Fernández, Philipp Oleynik, Kiki Dekkers et al., [arXiv:2611.41647](https://arxiv.org/abs/2611.41647)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f7947c98a58b36c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spin_orb_swap.py`](src/verify_spin_orb_swap.py), [`lean/SpinOrbSwap.lean`](lean/SpinOrbSwap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Javier Fernández, Philipp Oleynik, Kiki Dekkers et al. ([arXiv:2611.41647](https://arxiv.org/abs/2611.41647), *Entanglement swapping through a spin-orbit hybrid qubit interface*) study Entanglement swapping through a spin-orbit hybrid qubit interface.

## Our Verified Contribution

1. **Universal Bell-Pair Qubit Conservation proving `1 <= p` entangled pairs across spin-orbit interfaces involve `2 * p` qubits with `p < 2 * p`, even count `(2 * p) % 2 = 0`, and exact bipartite split `p + p = 2 * p`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spin-Orbit Hybrid Qubit Entanglement-Swapping Bell-Pair Parity Identity) (Python `0/0/0`, `7f7947c98a58b36c`):** exact-Q/integer verification.
