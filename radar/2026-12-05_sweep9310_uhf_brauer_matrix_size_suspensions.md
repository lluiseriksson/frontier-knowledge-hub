# Sweep #9310 — Prescribed Matrix Size & Sharp Overlap Exponents for UHF Brauer Classes on Suspensions (`arXiv:2611.29404`, Cycle #657)

- **Date:** 2026-12-05
- **Paper:** *Prescribed matrix size for UHF Brauer classes on suspensions*, `arXiv:2611.29404` (`Algebraic Topology & Operator Algebras / Topological Brauer Groups`)
- **Contribution:** [#8976 — `contributions/2026-12-05_uhf_brauer_matrix_size_suspensions/NOTE.md`](../contributions/2026-12-05_uhf_brauer_matrix_size_suspensions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9340` | **Lemma ID:** `LEM-2026-12-05-333316016`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_uhf_brauer_matrix_size_suspensions.py`, `-W error`, 246 exact checks, sha256 `5329cc145b3c0a7233ab9ebd35ced7a070d3b93b7b9d9b92fa8057b766efe0ee`) + Lean 4.36.0 (`UhfBrauerMatrixSizeSuspensions.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5329cc145b3c0a7233ab9ebd35ced7a070d3b93b7b9d9b92fa8057b766efe0ee`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Unital fixed-size stabilization (`thm:main`, `cor:orders`): a normalized stable `L`-twist `1 + x` on `Sigma Y` descends to a unital `M_k(L)`-bundle iff `k * x = 0` additively (`s` admissible iff additive order `a | s`), realizing overlaps at every stage `N >= 0` with `2 l^N >= dim Y`.
Multiplicity clutching span (`lem:mult`, `prop:span`): two continuous frame legs `M_k -> M_{kt} <- M_k` (`t = l^N`) yield clutching unit `u = ([eta_{f_+}]/t)^{-1} ([eta_{f_-}]/t)` cleanly satisfying `ku = k`.
Sharp overlap exponent on Moore spaces (`thm:moore`, `thm:sharp-moore`): on `S^{2m-1} U_p e^{2m}` with `p >= m` prime and `p` not dividing `l`, Bott integrality `(m-1)! != 0 mod p` forces multiplicity rank `l^N >= m` (`N_min = ceil(log_l m)`), separating finite spans like `l=2, p=m=3 -> M_{12}` from `M_6` and ordinary matrix bundles.
Period vs least unital size (`prop:projective`): for odd `l` over `Sigma RP^{2d}`, the tautological twist has multiplicative period `2` while `Ktilde^0(RP^{2d}) = Z/2^d` forces exponentially larger least unital size `2^d` at stage `N = 0`.
