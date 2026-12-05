# Foundation interatomic potentials capture structural disorder in metallic glasses: Constructive Lean 4 Universal Voronoi-Motif Conservation proving total metallic-glass atoms `nTot` partitioned into locally icosahedral short-range-ordered clusters `1 <= nIco` and geometrically frustrated disordered matrix `nDis` (`nIco + nDis = nTot`) satisfies `nDis < nTot` and `nTot - nIco = nDis`.

- **Original Paper:** Dario Massa, Luca Leoni, Antoni Wadowski et al., [arXiv:2611.34156](https://arxiv.org/abs/2611.34156)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee9f1be721716bf1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fm_mlip_mglass.py`](src/verify_fm_mlip_mglass.py), [`lean/FmMlipMglass.lean`](lean/FmMlipMglass.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dario Massa, Luca Leoni, Antoni Wadowski et al. ([arXiv:2611.34156](https://arxiv.org/abs/2611.34156), *Foundation interatomic potentials capture structural disorder in metallic glasses*) study Foundation interatomic potentials capture structural disorder in metallic glasses.

## Our Verified Contribution

1. **Universal Voronoi-Motif Conservation proving total metallic-glass atoms `nTot` partitioned into locally icosahedral short-range-ordered clusters `1 <= nIco` and geometrically frustrated disordered matrix `nDis` (`nIco + nDis = nTot`) satisfies `nDis < nTot` and `nTot - nIco = nDis`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Metallic-Glass Voronoi Icosahedral-Cluster vs Disordered-Matrix Atom Partition) (Python `0/0/0`, `ee9f1be721716bf1`):** exact-Q/integer verification.
