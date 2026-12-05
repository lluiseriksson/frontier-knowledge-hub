# Physical quasar pairs in DESI DR1 as tracers of protoclusters at $z\approx2$: Constructive Lean 4 Universal Quasar-Pair Census proving partitioning `tot` candidate angular quasar pairs into physical protocluster-tracing pairs `1 <= nPhys` and line-of-sight projections `nProj` (`nPhys + nProj = tot`) satisfies `nProj < tot` and `tot - nPhys = nProj`.

- **Original Paper:** Martin G. Richarte, Diego G. Lambas, [arXiv:2611.34350](https://arxiv.org/abs/2611.34350)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fc78f5e13094bd61`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_desi_qso_protcl.py`](src/verify_desi_qso_protcl.py), [`lean/DesiQsoProtcl.lean`](lean/DesiQsoProtcl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Martin G. Richarte, Diego G. Lambas ([arXiv:2611.34350](https://arxiv.org/abs/2611.34350), *Physical quasar pairs in DESI DR1 as tracers of protoclusters at $z\approx2$*) study Physical quasar pairs in DESI DR1 as tracers of protoclusters at $z\approx2$.

## Our Verified Contribution

1. **Universal Quasar-Pair Census proving partitioning `tot` candidate angular quasar pairs into physical protocluster-tracing pairs `1 <= nPhys` and line-of-sight projections `nProj` (`nPhys + nProj = tot`) satisfies `nProj < tot` and `tot - nPhys = nProj`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DESI DR1 z=2 Quasar-Pair Physical-Protocluster vs Chance-Projection Partition) (Python `0/0/0`, `fc78f5e13094bd61`):** exact-Q/integer verification.
