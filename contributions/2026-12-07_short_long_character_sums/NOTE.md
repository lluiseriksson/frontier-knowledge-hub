# Cycle #1349 — Large Values of Short and Long Character Sums at Prescribed Endpoints

- **Source:** [arXiv:2612.07525](https://arxiv.org/abs/2612.07525) (`math.NT`)
- **Authors:** Zikang Dong, Shengbo Zhao, Guang-Liang Zhou
- **Scope:** Exact modular Legendre symbol $\left(\frac{n}{q}\right)$ partial-sum complementarity, dual prefix-tail identity $\Delta_q(t)$ vs. $\Delta_q^-(q/N)$, Schur / Pólya–Vinogradov elementary bounds across all odd primes $q \le 97$, all $\binom{24}{2} = 276$ odd-prime quadratic reciprocity checks, and exact smooth integer count $\Psi(x, y)$, plus 20 zero-import constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, pure integer): [`verify_short_long_character_sums.py`](verify_short_long_character_sums.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`ShortLongCharacterSums.lean`](lean/ShortLongCharacterSums.lean)
