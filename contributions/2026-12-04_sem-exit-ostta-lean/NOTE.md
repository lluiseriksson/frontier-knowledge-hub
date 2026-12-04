# When Unknowns Share the Domain: Semantic Exit Competition for CLIP-Based Open-Set Test-Time Adaptation: Constructive Lean 4 Universal Open-Set Stream Conservation proving incoming target samples `nTot` routed to closed-set known classes `nKnown` vs semantic-exit unknown bucket `nUnk` (`nKnown + nUnk = nTot`) satisfy `nKnown <= nTot ∧ nTot - nKnown = nUnk`

- **Original Paper:** Yongguang Li, Jindong Li, He Kong, Runliang Niu, QianLi Xing, Qi Wang, [arXiv:2612.05068](https://arxiv.org/abs/2612.05068)
- **Date (UTC):** 2026-12-04T19:00:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5aae029fa91e3023`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sem_exit_ostta.py`](src/verify_sem_exit_ostta.py), [`lean/SemExitOstta.lean`](lean/SemExitOstta.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yongguang Li, Jindong Li, He Kong, Runliang Niu, QianLi Xing, Qi Wang ([arXiv:2612.05068](https://arxiv.org/abs/2612.05068), *When Unknowns Share the Domain: Semantic Exit Competition for CLIP-Based Open-Set Test-Time Adaptation*) study When Unknowns Share the Domain: Semantic Exit Competition for CLIP-Based Open-Set Test-Time Adaptation.

## Our Verified Contribution

1. **Universal Open-Set Stream Conservation proving incoming target samples `nTot` routed to closed-set known classes `nKnown` vs semantic-exit unknown bucket `nUnk` (`nKnown + nUnk = nTot`) satisfy `nKnown <= nTot ∧ nTot - nKnown = nUnk` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CLIP Open-Set Test-Time Adaptation Known-vs-Unknown Semantic Exit Conservation) (Python `0/0/0`, `5aae029fa91e3023`):** exact-Q/integer verification.
