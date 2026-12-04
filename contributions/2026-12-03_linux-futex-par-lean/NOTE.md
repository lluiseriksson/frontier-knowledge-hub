# Lightning-Speed Futexes: Constructive Lean 4 Universal futex wake-all barrier-speedup theorem (`2 ≤ N`, `0 < tw`)

- **Original Paper:** Jean-Pierre Lozi, Julia Lawall, [arXiv:2612.03917](https://arxiv.org/abs/2612.03917)
- **Date (UTC):** 2026-12-04T02:33:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae87bbb86afb4dc4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_linux_futex_par.py`](src/verify_linux_futex_par.py), [`lean/LinuxFutexPar.lean`](lean/LinuxFutexPar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jean-Pierre Lozi, Julia Lawall ([arXiv:2612.03917](https://arxiv.org/abs/2612.03917), *Lightning-Speed Futexes*) study Lightning-Speed Futexes.

## Our Verified Contribution

1. **Universal futex wake-all barrier-speedup theorem (`2 ≤ N`, `0 < tw`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Linux Kernel `Lightning-Speed Futexes`: Parallel vs Serial Wake-All Barrier Law) (Python `0/0/0`, `ae87bbb86afb4dc4`):** exact-Q/integer verification.
