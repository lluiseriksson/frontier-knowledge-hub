# Discretisation in Algebraic K-Theory of Independent Ample Groupoids & Steinberg Algebras (arXiv:2610.38791)

- **Authors:** Guillermo Cortiñas (UBA / CONICET), Xin Li (Glasgow)
- **Core Results:**
  - **Independent Ample Groupoids & Discretisation:** For any independent ample groupoid `G = S \ltimes \whL` over a locally finite weak semilattice `L` with character space `\whL`, the discrete groupoid `G_d = S \ltimes L^\times` and proper étale correspondence `Omega : G_d -> G` induce unconditional equivalences on permutative bisection `K`-theory `K(B_G)` (`Corollary cor:Disc`) together with excision and continuity, without assuming Baum-Connes or isomorphism conjectures.
  - **Steinberg Algebras & Artin Inverse Semigroups:** Establishes `K`, `KH`, `HH`, `HC` discretisation for proper universal groupoids; `KH` and `HP` discretisation for self-similar higher-rank graph groupoids via iterated Cuntz-Pimsner / Pimsner-Voiculescu sequences (`thm:discg`); and `KH` discretisation for Artin inverse semigroups `S(\Gamma)` whenever the complementary graph `\Gamma^{\mathrm{cop}}` is connected (`coro:discartin`), isolating twisted Bass nil-`K` groups as the exact obstruction for ordinary algebraic `K`.
- **Verification:** `verify_steinberg_groupoid_discretisation_k.py` + `SteinbergGroupoidDiscretisationK.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
