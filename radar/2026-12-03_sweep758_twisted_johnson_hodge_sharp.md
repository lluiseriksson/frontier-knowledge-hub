# Sweep #758 — `arXiv:2612.04145` (`twisted_johnson_hodge_sharp`)

- **Date:** 2026-12-03
- **Paper:** Digjoy Paul, *"Centralizer Algebras for Alternating Tensor Spaces and Twisted Johnson Graphs"* ([arXiv:2612.04145](https://arxiv.org/abs/2612.04145))
- **Opportunity ID:** `OPP-2026-12-03-781`
- **Lemma Ledger ID:** `LEM-2026-12-03-14777`
- **Contribution:** [`contributions/2026-12-03_twisted_johnson_hodge_sharp/NOTE.md`](../contributions/2026-12-03_twisted_johnson_hodge_sharp/NOTE.md)
- **SHA-256 Certificate:** `ccd8506fbc808fa69518e2d67b7a491388977dfd6eeac80eb39f09dc3538cecf`
- **Lean 4.36.0 Proof:** `20/20` theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Verified Advances
1. **Proposition 5.2 Proof Repair & Exact Switching Group (`Aut_sw = S_n`):** Identified that Proposition 5.2 only ruled out bare complementation `psi` at `n = 2k`, leaving the coset `S_{2k}*psi` unchecked. Proved the switching-invariant Triangle Sign Dichotomy (Type-I `+1` vs Type-II `-1`), which gives balanced `<=> k = 1`, antibalanced `<=> k = n - 1`, rules out ALL of `S_{2k}*psi` even under arbitrary vertex switching, and establishes `Aut_sw(J~(n,k)) = S_n`.
2. **Hodge–Simplicial Unification & Poincaré–Hodge Duality:** Proved `A(J~(n,k)) = d_{k-1} partial_k - k*I = (n-k)*I - partial_{k+1} d_k` (unifying Thms 4.2–4.4 in 2 lines from `partial_k partial_{k+1} = 0`) and `star * A(J~(n,k)) * star^{-1} = -A(J~(n,n-k))` with `star(delta_S) = (-1)^{sum S} delta_{S^c}`.
3. **Exact `n`-Independent Blue/Red Edge Law:** Proved `E^+(n,k)/E(n,k) = (floor(k/2)+1)/(2*floor(k/2)+1)` and `(E^+ - E^-)/E = 1/(2*floor(k/2)+1)` for all `1 <= k < n`.
4. **Full Exact Audit:** Verified `2,016` 1-cocycle checks, `18` Thm. 3.7 character-vs-combinatorial `|B_{n,lam}|` dimension matches, `15` full-rank orthogonal eigenspace bases, and `11` exhaustive strict automorphism groups (`0` elements in `S_{2k}*psi`).
