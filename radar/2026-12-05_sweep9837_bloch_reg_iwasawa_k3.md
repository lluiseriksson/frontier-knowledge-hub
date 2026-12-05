# Sweep #9837 — Bloch-Regulator Principal Parts of Cyclotomic Iwasawa Pseudomeasures (`arXiv:2608.29587`, Cycle #730)

- **Date:** 2026-12-05
- **Paper:** *Bloch-regulator Principal Parts of Cyclotomic Iwasawa Pseudomeasures*, `arXiv:2608.29587` (`Algebraic K-Theory & Iwasawa Theory (Bloch Regulator)`)
- **Contribution:** [#9453 — `contributions/2026-12-05_bloch_reg_iwasawa_k3/NOTE.md`](../contributions/2026-12-05_bloch_reg_iwasawa_k3/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9867` | **Lemma ID:** `LEM-2026-12-05-333316089`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bloch_reg_iwasawa_k3.py`, `-W error`, 36 exact Iwasawa-weight/Teichmuller-residue checks, sha256 `aae725460e959c86770ab3831741204b9b6ce7db071799253607290a2b1cac85`) + Lean 4.36.0 (`BlochRegIwasawaK3.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `aae725460e959c86770ab3831741204b9b6ce7db071799253607290a2b1cac85`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Principal-part theorem (`Theorem thm:intro-main-principal-part`): isolates all poles in the j == -1 (mod p-1) branch with pp(I_{xi,p}) = D_{p,K}^{[p]}(eta_xi) pp(Z_{1/2}).
- Local K_3 realization (`Corollary cor:intro-local-K3-realization`): establishes pp(I_{xi,p}) = 0 iff eta_xi = 0 in K_3(K; Z_p) for p > 3, realizing K_3(K; Z_p) ~= O_K pp(Z_{1/2}).
- Arithmetic knot invariant: derives a finite-polylogarithm vanishing test for the local K_3-class of the knot 5_2.
