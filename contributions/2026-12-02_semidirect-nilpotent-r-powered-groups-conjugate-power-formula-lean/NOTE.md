# Semi-Direct Products of Nilpotent R-Powered Groups: 100% Zero-Axiom Lean 4 Proofs of Conjugate-Power Product, Normal Closure & External Semidirect Power Formula

- **Original Paper:** Carl Friedrich Ginster, Rugare Kwashira & Jules Mba, [arXiv:2612.01227](https://arxiv.org/abs/2612.01227)
- **Date (UTC):** 2026-12-03T00:52:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b5ccbd4757253ee7`), Lean 4.36.0 `3/3` (**3/3 ZERO AXIOMS `[]`**)
- **Files:** [`src/verify_semidirect_nilpotent_powers.py`](src/verify_semidirect_nilpotent_powers.py), [`lean/SemidirectNilpotentPowers.lean`](lean/SemidirectNilpotentPowers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Carl Friedrich Ginster, Rugare Kwashira, and Jules Mba ([arXiv:2612.01227](https://arxiv.org/abs/2612.01227), *Semi-Direct Products of Nilpotent R-Powered Groups*) develop Hall-Petresco / `R`-powered structures on semi-direct products via the key conjugate-power product identity `(a g)^n g^{-n} = prod_{i=0}^{n-1} g^i a g^{-i}` (`lem: aq^n q^{-n}`), its normal-subgroup closure corollary (`cor: aq^n q^{-n} in A`), and the external semidirect-product power law (`cor: nilpotent external semi-direct product`).

## Our Verified Contribution

1. **100% Zero-Axiom (`3/3 []`) Universal Group & External Semidirect-Product Power Proofs (Lean 4):** Over EVERY abstract group `G`, proves `(a * g)^n * g^{-n} = prod_{i=0}^{n-1} (g^i * a * g^{-i})` for ALL `n : Nat`, proves `(a * g)^n * g^{-n} in A` for ANY normal subgroup `A <= G`, and proves the external semidirect-product power formula `(a, g)^n = (prod_{i=0}^{n-1} phi(g^i)(a), g^n)` — all three with **ZERO axioms (`[]`)**!
2. **564-Check Heisenberg `UT_3(Z/5)` & Semidirect-Product Exact Audit (Python `0/0/0`):** Runs `200` exact Heisenberg `UT_3(Z/5)` conjugate-power checks, `300` external semidirect-product checks, and `64` class-2 nilpotent commutator/Hall-Petresco checks.
