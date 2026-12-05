# Sweep #10325 — Higher K-Group Isomorphisms & Almost K-Equivalence for Arithmetically Equivalent Fields (`arXiv:2607.26685`, Cycle #773)

- **Date:** 2026-12-05
- **Paper:** *On the higher algebraic K-groups of arithmetically equivalent number fields*, `arXiv:2607.26685` (`Arithmetic Geometry, Gassmann Equivalence & Algebraic K-Theory`)
- **Contribution:** [#9863 — `contributions/2026-12-05_komiya_arith_equiv_k_groups/NOTE.md`](../contributions/2026-12-05_komiya_arith_equiv_k_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10355` | **Lemma ID:** `LEM-2026-12-05-333316132`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_komiya_arith_equiv_k_groups.py`, `-W error`, 596 exact Gassmann-Aff(Z/8)/Borel-rank checks, sha256 `756c7fd0d05a2f22f74cd0976c3e6f874c7e761848b64efc8a9eab8cc06739b0`) + Lean 4.36.0 (`KomiyaArithEquivKGroups.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `756c7fd0d05a2f22f74cd0976c3e6f874c7e761848b64efc8a9eab8cc06739b0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Odd K-group invariance & almost K-equivalence (`Main Theorem A`): sharpens Komatsu's bound from p nmid [L:k_1] to p nmid nu via continuous etale cohomology and Rost-Voevodsky.
- Infinite non-isomorphic K-equivalent fields (`Main Theorem B`): locally integrally equivalent totally imaginary fields yield full K_n isomorphism for all n >= 0.
- Mackey & Shapiro Galois reduction: reduces global p-primary K-groups to local decomposition comparisons.
