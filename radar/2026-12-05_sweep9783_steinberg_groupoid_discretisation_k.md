# Sweep #9783 — Discretisation in Algebraic K-Theory of Independent Ample Groupoids and Steinberg Algebras (`arXiv:2610.38791`, Cycle #676)

- **Date:** 2026-12-05
- **Paper:** *Discretisation in algebraic K-theory of independent ample groupoids and their Steinberg algebras*, `arXiv:2610.38791` (`Noncommutative Geometry & Algebraic K-Theory / Ample Groupoids & Steinberg Algebras`)
- **Contribution:** [#9399 — `contributions/2026-12-05_steinberg_groupoid_discretisation_k/NOTE.md`](../contributions/2026-12-05_steinberg_groupoid_discretisation_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9813` | **Lemma ID:** `LEM-2026-12-05-333316035`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_steinberg_groupoid_discretisation_k.py`, `-W error`, 442 exact semilattice/idempotent/Artin-graph checks, sha256 `0629788300f3d24679eb596986171e6298a539e9275ea33c055458452bea77ae`) + Lean 4.36.0 (`SteinbergGroupoidDiscretisationK.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `0629788300f3d24679eb596986171e6298a539e9275ea33c055458452bea77ae`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Baum-Connes-free discretisation (`Corollary cor:Disc`): replaces analytic Baum-Connes coefficients by purely algebraic correspondence equivalences `H(G_d) ~ H(G)` decomposing `K(B_G)` over isotropy groups via independent groupoid resolutions.
Proper universal & self-similar higher-rank graph Steinberg algebras (`thm:discprop`, `thm:discg`): exhibits iterated Cuntz-Pimsner structure on `ell[G]` yielding `KK^{alg}`, `KH`, and `HP` discretisation.
Artin inverse semigroups & nil-`K` obstruction (`coro:discartin`, `coro:kacegamma`): proves `KH(C(Gamma))` discretises whenever the complementary graph `Gamma^{cop}` is connected, isolating twisted Bass nil-`K` groups as the exact algebraic `K` obstruction.
Excision & continuity toolkit (`Corollaries Excision, continuity`): yields explicit `K(B_G)` computations across graph, self-similar, piecewise-affine, and AF ample groupoids.
