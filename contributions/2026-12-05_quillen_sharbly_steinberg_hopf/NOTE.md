# Equivalence of Quillen & Sharbly Hopf Structures on Steinberg Homology (arXiv:2609.38735)

- **Authors:** Urshita Pal, Sam Payne
- **Core Results:**
  - **Coincidence of Bigraded Hopf Structures (`Theorem thm:main`):** Proves that the Ash-Miller-Patzt sharbly Hopf structure and the Brown-Chan-Galatius-Payne Quillen spectral sequence Hopf structure on `H = oplus_{n,k >= 0} H_k(GL_n(Z); St_n)` coincide completely across product, coproduct, unit, counit, and antipode.
  - **Join & Parabolic Restriction Universality (`Props prop:product, prop:coproduct`, `Thms thm:amp, thm:bcgp`):** Shows both Hopf structures are equivariant lifts of the canonical join map `mu: St_m x St_n -> St_{m+n}` and the parabolic restriction coproduct `delta[[v_1,...,v_n]] = sum_S sgn(sigma_S) [[v_S]] x [[bar{v}_{S^c}]]`.
- **Verification:** `verify_quillen_sharbly_steinberg_hopf.py` + `QuillenSharblySteinbergHopf.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
