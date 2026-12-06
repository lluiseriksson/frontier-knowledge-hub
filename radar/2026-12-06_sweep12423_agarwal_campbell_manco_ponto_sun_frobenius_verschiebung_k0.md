# Sweep #12423 — Agarwal et al. (arXiv:2507.05956): Frobenius & Verschiebung for K-Theory of Endomorphisms (`arXiv:2507.05956`, Cycle #1091)

- **Date:** 2026-12-06
- **Paper:** *Frobenius and Verschiebung for K-theory of endomorphisms*, `arXiv:2507.05956` (`math.KT`)
- **Contribution:** [#11627 — `contributions/2026-12-06_agarwal_campbell_manco_ponto_sun_frobenius_verschiebung_k0/NOTE.md`](../contributions/2026-12-06_agarwal_campbell_manco_ponto_sun_frobenius_verschiebung_k0/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12453` | **Lemma ID:** `LEM-2026-12-06-333316450`
- **Verification:** **CLEAN PASS** — 172 zero-float exact-Q/Z checks pass (SHA-256 `8ccdc93f4cca263d237809beb077cd8e3125008137ac5c9fde8630312e883c0c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact matrix powers F^n(A) = A^n and cyclic block-shift Verschiebung V_n(A) reproducing big Witt log det(I - t V_n(A)) = log det(I - t^n A).
Confirmed ghost image of V_n(A)^k equals n*tr(A^{k/n}) when n|k and 0 otherwise, plus F^n(V_n(A)) = n*A on all iterated trace components.
Formalized 20 constructive Lean 4.36.0 theorems checking Frobenius/Verschiebung composition, ghost slot branching, and block rank multiplicativity.
