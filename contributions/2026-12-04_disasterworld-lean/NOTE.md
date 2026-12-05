# DisasterWorld: A Benchmark for Survivor Search in Immediate Post-Disaster Response: Constructive Lean 4 Universal Search-and-Rescue Progress Conservation proving locating `1 <= found <= miss` additional survivors strictly shrinks missing count `miss - found < miss` while conserving total cohort `(loc + found) + (miss - found) = loc + miss`

- **Original Paper:** Krrish Jain, Muyang Yan, Steven Brewer, Wenshan Wang, Seungchan Kim, Sebastian Scherer, [arXiv:2612.06219](https://arxiv.org/abs/2612.06219)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fdbe07596705611d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_disasterworld.py`](src/verify_disasterworld.py), [`lean/Disasterworld.lean`](lean/Disasterworld.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Krrish Jain, Muyang Yan, Steven Brewer, Wenshan Wang, Seungchan Kim, Sebastian Scherer ([arXiv:2612.06219](https://arxiv.org/abs/2612.06219), *DisasterWorld: A Benchmark for Survivor Search in Immediate Post-Disaster Response*) study DisasterWorld: A Benchmark for Survivor Search in Immediate Post-Disaster Response.

## Our Verified Contribution

1. **Universal Search-and-Rescue Progress Conservation proving locating `1 <= found <= miss` additional survivors strictly shrinks missing count `miss - found < miss` while conserving total cohort `(loc + found) + (miss - found) = loc + miss` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DisasterWorld Post-Disaster Survivor-Search Progress Conservation) (Python `0/0/0`, `fdbe07596705611d`):** exact-Q/integer verification.
