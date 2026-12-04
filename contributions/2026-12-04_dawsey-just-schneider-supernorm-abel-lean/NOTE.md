# A 'Supernormal' Partition Statistic (arXiv:2107.14284v2, Conjecture 4.1 / label conj1): Constructive Lean 4.36.0 Inductive Abel Summation Identity & Prime-Zeta Kernel

- **Original Source:** Madeline Locus Dawsey, Matthew Just, Robert Schneider, [arXiv:2107.14284](https://arxiv.org/abs/2107.14284)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e11ee560767b451e`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_dawsey_supernorm_abel.py`](src/verify_dawsey_supernorm_abel.py), [`lean/DawseySupernormAbel.lean`](lean/DawseySupernormAbel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Madeline Locus Dawsey, Matthew Just, and Robert Schneider ([arXiv:2107.14284v2](https://arxiv.org/abs/2107.14284), *J. Number Theory* 241 (2022), 120-141) introduce the bijective supernorm map between integer partitions and prime factorizations, posing Conjecture 4.1 (`\label{conj1}` in Section 4 `\label{sect5}`): whenever the Cesaro mean `L_f = lim_{N->inf} (1/N) sum_{k=1}^N f(k)` exists, `lim_{s->1+} (sum_p f(idx(p)) p^-s) / (sum_p p^-s) = L_f`.

## Our Verified Contribution

1. **Arbitrary-Length Inductive Abel Summation by Parts & Zero-Axiom Prime-Zeta Kernel (Lean 4 `2/2`, `0 Classical.choice`):** proves `abel_summation_antitone_nat` constructively for every arithmetic sequence `f : Nat -> Nat` and every antitone weight `a : Nat -> Nat` (`weightedSum f a (n+1) = abelDiffSum f a n + partialSum f (n+1) * a n`), plus exact zero-axiom `[]` `(M=4, p=[2,3,5,7])` kernel.
2. **Exact Rational Prime-Zeta Abel Summation Audit (Python `0/0/0`):** verifies exact rational Abel summation and `f == 1` telescoping identity for `s = 2, 3` up to the first 24 primes.
