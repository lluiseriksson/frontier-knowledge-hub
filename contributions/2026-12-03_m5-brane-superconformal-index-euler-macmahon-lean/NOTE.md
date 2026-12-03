# Exact M5-Brane Superconformal Index: Constructive Lean 4 Universal Pentagonal Exponent Parity, SU(2) Clebsch-Gordan Conservation & Zero-Axiom [] N=1 Schur q^{15} Kernel

- **Original Paper:** Mathew Bullimore & Rishi Mouland, [arXiv:2612.04211](https://arxiv.org/abs/2612.04211)
- **Date (UTC):** 2026-12-03T08:16:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1379c548d51eddf9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_m5_brane_superconformal_index.py`](src/verify_m5_brane_superconformal_index.py), [`lean/M5BraneSuperconformalIndex.lean`](lean/M5BraneSuperconformalIndex.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mathew Bullimore and Rishi Mouland ([arXiv:2612.04211](https://arxiv.org/abs/2612.04211), *The Exact M5-brane Superconformal Index*) formulate the exact superconformal index of `N` M5-branes, proving the `N=1` case and the large-`N` supergravity limit.

## Our Verified Contribution

1. **Universal Pentagonal-Exponent Parity, Universal `SU(2)` Spin-1 Clebsch-Gordan Conservation & Zero-Axiom `[]` `N=1` Schur Index `q^{15}` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `k*(3k-1)` is always even for all `k : Int`, proves `(2a+1)*3 = (2(a+1)+1)+(2a+1)+(2(a-1)+1)`, and kernel-certifies `phi(q)*P(q) = 1 (mod q^{16})` for the `N=1` M5-brane Schur index with zero axioms.
2. **Exact `q^{35}` `N=1` Schur Index & `q^{12}` Large-`N` MacMahon 3D Plane-Partition Audit (Python `0/0/0`):** verifies `p(10)=42, p(20)=627, p(35)=14883`, MacMahon `[1,1,3,6,13,24,48,86,160,282,500,859,1479]`, and `36`-pair `SU(2)` Clebsch-Gordan conservation.
