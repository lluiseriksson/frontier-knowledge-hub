# Iterated Block Sorting and a Maximum Over Primes (Kurkov Conjecture): All-Zero-Axiom [] Lean 4 Kernel Execution, Exact n = 5 Anomaly b(8) = 16 != 15 & Prefix Stabilization

- **Original Paper:** Islam Mederov, [arXiv:2612.02738](https://arxiv.org/abs/2612.02738)
- **Date (UTC):** 2026-12-03T04:38:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7984ed7b264da44a`), Lean 4.36.0 `3/3` (**ALL 3 axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_iterated_block_sorting_primes.py`](src/verify_iterated_block_sorting_primes.py), [`lean/IteratedBlockSortingPrimes.lean`](lean/IteratedBlockSortingPrimes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Islam Mederov ([arXiv:2612.02738](https://arxiv.org/abs/2612.02738), *Iterated block sorting and a maximum over primes*) proves Mikhail Kurkov's conjecture that the eventual sequence `b(j)` obtained by fixing the first `t` entries and sorting remaining length-`t` blocks decreasingly for prime `t` and increasingly otherwise satisfies `b(p_{n-1} + 1) = max_{1 <= i <= n} p_i * (n + 1 - i)` for every `n >= 2` except the unique anomaly `n = 5` (`b(8) = 16` vs `max = 15`).

## Our Verified Contribution

1. **ALL-ZERO-AXIOM `[]` Kernel Execution of Iterated Block Sorting, Exact `n = 5` Anomaly & Prefix Stabilization (Lean 4 `3/3`, ALL 3 axiom-free `[]`, `0 Classical.choice`):** Proves constructively with **ZERO axioms (`[]`)**: (a) direct kernel execution of the exact iterated block-sorting process on `[1..24]` through stage `t = 8`, certifying `b(3) = 4, b(4) = 6, b(6) = 10` match `M(n)` AND certifying the unique `n = 5` anomaly `b(8) = 16 != 15 = M(5)`; (b) universal prefix stabilization theorem `(stageStep t xs).take t = xs.take t` for every `t` and `xs` with `(xs.take t).length = t`; and (c) exact kernel-verified Kurkov prime-maximum sequence `M(2..8) = [4, 6, 10, 15, 22, 33, 44]`.
2. **Exact Simulation Through `n = 14` & 14 Strict Prime Records Audit (Python `0/0/0`):** Simulates iterated block sorting on `[1..300]` (and `[1..400]` cross-check), confirming `12/12` Kurkov matches for `n = 2..14` (`n != 5`), unique anomaly `(5, 8, 16, 15)`, and `14/14` strict prime records `b(p + 1)`.
