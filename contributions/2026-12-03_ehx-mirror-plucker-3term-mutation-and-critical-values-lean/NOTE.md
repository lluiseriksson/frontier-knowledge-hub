# Hidden Critical Points of the Eguchi-Hori-Xiong Mirror: Constructive Lean 4 Exact Gr(2,4) Plucker 3-Term Exchange Relation, Total-Positivity Mutation & P^{n-1} Critical Values

- **Original Paper:** Linda Chen & Elana Kalashnikov, [arXiv:2612.02828](https://arxiv.org/abs/2612.02828)
- **Date (UTC):** 2026-12-03T03:40:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17f15b33a36fbdde`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_ehx_mirror_plucker_mutation.py`](src/verify_ehx_mirror_plucker_mutation.py), [`lean/EhxMirrorPluckerMutation.lean`](lean/EhxMirrorPluckerMutation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Linda Chen and Elana Kalashnikov ([arXiv:2612.02828](https://arxiv.org/abs/2612.02828), *Hidden critical points of the Eguchi--Hori--Xiong mirror*) recover the missing critical points of the EHX Grassmannian superpotential `f` needed to determine the quantum cohomology ring `QH^*(Gr(k, n))` via relative critical locus closure and equivalently via Plucker coordinate cluster mutations.

## Our Verified Contribution

1. **Exact `Gr(2, 4)` 3-Term Plucker Exchange Relation, Total-Positivity Cluster Mutation & EHX `P^{n-1}` Critical Values (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) **exact 3-term Plucker identity** `p_{13} p_{24} = p_{12} p_{34} + p_{14} p_{23}` for EVERY `2 x 4` integer matrix (the algebraic heart of Plucker cluster mutations!); (b) exact total-positivity preservation under Plucker cluster mutation (`p_{ab} p_{cd} + p_{ad} p_{bc} > 0`); and (c) exact EHX mirror critical value on `Gr(1, n) = P^{n-1}`: `(n - 1) z^n + z^n = n z^n` at `z^n = q`.
2. **Grassmannian Schubert-Box, `2 x 4` Plucker Mutation & `P^{n-1}` EHX Audit (Python `0/0/0`):** Verifies `28` `Gr(k, n)` Young-box critical-point counts `== C(n, k)` (`n = 2..8`), `3` totally positive `2 x 4` Plucker mutation involutions, and `32` `P^{n-1}` EHX critical-point equations (`n = 2..9`).
