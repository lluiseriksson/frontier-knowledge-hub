# DUNE: Keeping Derived Memories Consistent with Changing Facts: Constructive Lean 4 Universal belief-revision consistency equivalence proving that when `u <= D` downstream derived memories are updated after a base-fact change, zero stale contradictions remain (`D - u = 0`) IFF all `D` dependent memories are propagated (`u = D`)

- **Original Paper:** Kexin Ma, Meng Zhang, Shenglin Chen, Changwu Zhang, Shixuan Liu, Ruochun Jin, [arXiv:2612.03740](https://arxiv.org/abs/2612.03740)
- **Date (UTC):** 2026-12-04T04:50:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae55fe93cd82db6b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dune_derived_mem.py`](src/verify_dune_derived_mem.py), [`lean/DuneDerivedMem.lean`](lean/DuneDerivedMem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kexin Ma, Meng Zhang, Shenglin Chen, Changwu Zhang, Shixuan Liu, Ruochun Jin ([arXiv:2612.03740](https://arxiv.org/abs/2612.03740), *DUNE: Keeping Derived Memories Consistent with Changing Facts*) study DUNE: Keeping Derived Memories Consistent with Changing Facts.

## Our Verified Contribution

1. **Universal belief-revision consistency equivalence proving that when `u <= D` downstream derived memories are updated after a base-fact change, zero stale contradictions remain (`D - u = 0`) IFF all `D` dependent memories are propagated (`u = D`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DUNE Derived-Memory Fact-Update Consistency Equivalence) (Python `0/0/0`, `ae55fe93cd82db6b`):** exact-Q/integer verification.
