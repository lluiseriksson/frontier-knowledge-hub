# Sweep #12945 — Scherotzke-Sibilla-Tomasini (arXiv:2505.00172): Formal Group Fourier-Mukai & Elliptic HH (`arXiv:2505.00172`, Cycle #1168)

- **Date:** 2026-12-06
- **Paper:** *Fourier-Mukai equivalences for formal groups and elliptic Hochschild homology*, `arXiv:2505.00172` (`math.AG`)
- **Contribution:** [#12082 — `contributions/2026-12-06_scherotzke_sibilla_tomasini_elliptic_hh_fm/NOTE.md`](../contributions/2026-12-06_scherotzke_sibilla_tomasini_elliptic_hh_fm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12975` | **Lemma ID:** `LEM-2026-12-06-333316527`
- **Verification:** **CLEAN PASS** — verify_scherotzke_sibilla_tomasini_elliptic_hh_fm.py PASS 49/49 + ScherotzkeSibillaTomasiniEllipticHH.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `8a62f5a14e91b75bd52581468eb8a36c411a5ed01faec104c2e2e8de050d377b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact formal group associativity for F_u(x,y) = x + y - u*x*y and discrete Fourier-Mukai convolution-to-pointwise multiplication across Z/nZ (n=3,4,5,6).
Checked Weierstrass invariants separating cuspidal (Delta=0, c4=0 -> Hodge G_a), nodal (Delta=0, c4!=0 -> ordinary G_m), and smooth elliptic (Delta=64) regimes.
Formalized 20 constructive Lean 4.36.0 theorems proving formal group unit/commutativity/G_a/G_m degeneration laws, Weierstrass discriminants, and Hodge exterior Euler identities.
