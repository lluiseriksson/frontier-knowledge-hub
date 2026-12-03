# Exposing Non-Hermitian OBC Spectra from Bulk Probes: Constructive Lean 4 Universal Hatano-Nelson Imaginary-Gauge Similarity, PBC-vs-OBC Strict Gap & Zero-Axiom [] 3x3 Kernel

- **Original Paper:** Ao Yang & Chen Fang, [arXiv:2612.04099](https://arxiv.org/abs/2612.04099)
- **Date (UTC):** 2026-12-03T09:22:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f41a4c6b4491147`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nonhermitian_obc_bulk_probe.py`](src/verify_nonhermitian_obc_bulk_probe.py), [`lean/NonHermitianOBCBulkProbe.lean`](lean/NonHermitianOBCBulkProbe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ao Yang and Chen Fang ([arXiv:2612.04099](https://arxiv.org/abs/2612.04099), *Exposing Open-Boundary Spectra and Complex Momenta from Bulk Measurements*) show how probing a periodic non-Hermitian bulk with a static local potential exposes the open-boundary (OBC) spectrum and complex generalized Brillouin zone momenta in the retarded Green's function.

## Our Verified Contribution

1. **Universal Hatano-Nelson Imaginary-Gauge Similarity `det(E*I - H_OBC) = det(E*I - H_Herm)`, Universal PBC-vs-OBC Strict AM-GM Spectral Gap `2ab < a^2+b^2` & Zero-Axiom `[]` `3x3` Similarity Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that asymmetric OBC chains `(t, r^2 t)` are isospectral to symmetric Hermitian chains `r*t` while PBC band edges strictly exceed OBC edges whenever `a != b`, and certifies exact `3x3` `S H_OBC S^{-1} = H_Herm` with zero axioms.
2. **Exact `L=5` Hatano-Nelson Similarity, 11-Point Charpoly Equality, PBC-vs-OBC Eigenvalue Separation & Exact Dyson Bulk-Probe Resolvent Audit (Python `0/0/0`):** verifies `det(5I - H_PBC) = 0` vs `det(5I - H_OBC) != 0` and exact Dyson identity `G_V - G_0 = G_0 V G_V`.
