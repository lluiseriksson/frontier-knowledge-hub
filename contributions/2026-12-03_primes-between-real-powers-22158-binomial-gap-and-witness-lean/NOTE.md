# Primes Between Consecutive Real Powers [x^2.2158, (x+1)^2.2158] under RH: Constructive Lean 4 Universal Binomial Gap Floor & 2 Zero-Axiom [] Exponent-Chain & Prime-Witness Kernels

- **Original Paper:** Balakrishnan Varadarajan, [arXiv:2612.04283](https://arxiv.org/abs/2612.04283)
- **Date (UTC):** 2026-12-03T07:03:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b1912b53562dd4ac`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_primes_between_real_powers.py`](src/verify_primes_between_real_powers.py), [`lean/PrimesBetweenRealPowers.lean`](lean/PrimesBetweenRealPowers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Balakrishnan Varadarajan ([arXiv:2612.04283](https://arxiv.org/abs/2612.04283), *Primes between consecutive real powers under the Riemann hypothesis*) proves under RH that `[x^alpha, (x+1)^alpha]` contains a prime for all real `x >= 1` and all `alpha >= 2.2158`, improving Chamberland-Straub's `2.25` and `2.2253`.

## Our Verified Contribution

1. **Universal Binomial Power-Gap Floor & 2 Zero-Axiom `[]` Exponent-Improvement & Prime-Witness Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal binomial gap lower bound `(x + 1)^k >= x^k + k * x^{k - 1}` for EVERY `x : Nat` and `k >= 1`; (b) **ZERO-AXIOM `[]`** exact cleared-integer improvement chain `2 < 2.2158 < 2.2253 < 2.25 < 3` (gains `0.0342` over `2.25` and `0.0095` over `2.2253`); and (c) **ZERO-AXIOM `[]`** deterministic trial-division primality kernel verifying explicit primes in `[n^2, (n+1)^2]` for ALL `n = 1..25`.
2. **Exact Cleared-Integer `[x^{277/125}, (x+1)^{277/125}]` (`x = 1..400`) & Legendre `[n^2, (n+1)^2]` (`n = 1..500`) Prime-Existence Audit (Python `0/0/0`):** Sieves all 49,098 primes up to 600,000 and verifies exact integer-power prime intervals at `alpha = 277/125 = 2.216` for all `x = 1..400` and `>= 2` primes in `[n^2, (n+1)^2]` for all `n = 1..500`.
