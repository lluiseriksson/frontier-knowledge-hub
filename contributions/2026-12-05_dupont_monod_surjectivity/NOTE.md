# On the Surjectivity Conjectures of Dupont and Monod (arXiv:2609.03963)

- **Authors:** Alexander Kupers (UToronto Scarborough), Daniil Rudenko (University of Chicago), Ismael Sierra (University of Glasgow)
- **Core Results:**
  - **Proof of Monod's Problem A' & Dupont's Conjecture (`Theorem thm:monod`):** For every connected semisimple Lie group `G` with finite centre, the comparison map `H^*_{bd,cts}(G; R) -> H^*_{cts}(G; R)` from bounded continuous cohomology to continuous cohomology is **surjective**, proving Monod's conjecture (`Conjecture 9.3.8`) and Dupont's geodesic-simplex boundedness conjecture.
  - **Hodge Correlator Cocycles for Borel Classes:** Represents stable Borel classes `Bo_{n, 2n-1} in H^{2n-1}(GL_n(C); R)` away from codimension-1 walls via bounded Hodge correlators and mollification, extending via Goncharov's stability criterion and reducing general simple Lie groups to `SL_n(C)` via compact duals (`H^*_{cts}(G; R) ~= H^*(G_u / K_u; R)`).
  - **Applications:** Gives a new proof of Gromov's conjecture on finiteness of simplicial volume for locally symmetric spaces of non-compact type, and bounded closed de Rham representatives on `Gamma \ G / K`.
- **Verification:** `verify_dupont_monod_surjectivity.py` + `DupontMonodSurjectivity.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).