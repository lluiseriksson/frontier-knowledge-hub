# Sweep #12433 — Antrobus (arXiv:2506.23911): BV Structure on Hochschild Cohomology of Twisted Tensor Products (`arXiv:2506.23911`, Cycle #1101)

- **Date:** 2026-12-06
- **Paper:** *BV structure on the Hochschild cohomology of twisted tensor products*, `arXiv:2506.23911` (`math.KT`)
- **Contribution:** [#11638 — `contributions/2026-12-06_antrobus_bv_twisted_tensor_frob/NOTE.md`](../contributions/2026-12-06_antrobus_bv_twisted_tensor_frob/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12463` | **Lemma ID:** `LEM-2026-12-06-333316460`
- **Verification:** **CLEAN PASS** — 72 zero-float exact-Q/Z QCI Frobenius checks pass (SHA-256 `eddbeb94bbeab279b4deaabc435c7f979dc508cc12cb9fcad4341c942db1ac06`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed exact rational Gram matrices and verified Frobenius associativity <a*b,c>=<a,b*c> and nondegeneracy on Lambda_q(n,m) across q in {-1,2,1/3,3/2}.
Derived and verified exact closed-form diagonal Nakayama automorphism nu(x^i y^j) = q^{j(n-1)-i(m-1)} x^i y^j across all basis pairs.
Formalized 20 constructive Lean 4.36.0 theorems proving the Nakayama exponent difference identity, bicharacter distributivity, and BV shift arithmetic.
