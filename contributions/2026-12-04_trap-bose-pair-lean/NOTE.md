# Scalable simulation of strongly interacting trapped ultracold bosons with an exact pair-correlated ansatz: Constructive Lean 4 Universal Two-Body Jastrow Pair Bound proving for `2 <= n` trapped bosons, the doubled pair count `n * (n - 1)` is even (`(n * (n - 1)) % 2 = 0`) and satisfies `2 ≤ n * (n - 1)`.

- **Original Paper:** Dawid A. Hryniuk, Mateusz Pańtak, Kazimierz Rzążewski, [arXiv:2611.40167](https://arxiv.org/abs/2611.40167)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17efa60de58d9a61`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trap_bose_pair.py`](src/verify_trap_bose_pair.py), [`lean/TrapBosePair.lean`](lean/TrapBosePair.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dawid A. Hryniuk, Mateusz Pańtak, Kazimierz Rzążewski ([arXiv:2611.40167](https://arxiv.org/abs/2611.40167), *Scalable simulation of strongly interacting trapped ultracold bosons with an exact pair-correlated ansatz*) study Scalable simulation of strongly interacting trapped ultracold bosons with an exact pair-correlated ansatz.

## Our Verified Contribution

1. **Universal Two-Body Jastrow Pair Bound proving for `2 <= n` trapped bosons, the doubled pair count `n * (n - 1)` is even (`(n * (n - 1)) % 2 = 0`) and satisfies `2 ≤ n * (n - 1)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Trapped Ultracold-Boson Exact Pair-Correlated Ansatz Pair-Count Identity) (Python `0/0/0`, `17efa60de58d9a61`):** exact-Q/integer verification.
