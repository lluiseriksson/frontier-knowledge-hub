# Sweep #11400 — Direct Sum Splitting of Localizing Invariants for Constructible Sheaves via Exodromy (`arXiv:2512.12810`, Cycle #958)

- **Date:** 2026-12-06
- **Paper:** *Localizing invariants of constructible sheaves*, `arXiv:2512.12810` (`Higher Algebra, Localizing Invariants & Stratified Sheaf Theory`)
- **Contribution:** [#10738 — `contributions/2026-12-06_bai_haine_localizing_constructible_sheaves/NOTE.md`](../contributions/2026-12-06_bai_haine_localizing_constructible_sheaves/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11430` | **Lemma ID:** `LEM-2026-12-06-333316317`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bai_haine_localizing_constructible_sheaves.py`, `-W error`, 66 exact poset open-closed recollement & Cartan-block decomposition checks, sha256 `bcfd7f72db0fa01ba7d81beae3f20406bc9799629f9ca66dd222ae61efa3e5f7`) + Lean 4.36.0 (`BaiHaineLocalizingConstructibleSheaves.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `bcfd7f72db0fa01ba7d81beae3f20406bc9799629f9ca66dd222ae61efa3e5f7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Poset & Constructible Splitting (Theorems 0.1 & 0.2): left Kan extensions split Fun(C, E) -> P and constructible sheaves Cons_P(X; E) across strata.
- Reversed Exodromic Recollements & Lattice Conjecture (Remark 0.3 & Corollary 0.4): uses extra left adjoints i_sharp^c and j_!^L from exodromy to reverse open-closed recollements with strongly left adjoint pullbacks.
