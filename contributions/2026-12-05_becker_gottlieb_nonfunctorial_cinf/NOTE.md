# Non-Functoriality of the Becker--Gottlieb Transfer via `C_infty`-Algebras (arXiv:2610.18718)

- **Authors:** Florian Naef, Robin Stoll
- **Core Results:**
  - **Counterexample on Rational Cohomology (`Theorem thm:main`, `Prop prop:example`):** For every even `n >= 4`, constructs fibrations `E_xi ->^g E ->^f S^{n+1}` where `f` has fiber `S^2 v S^n` classified by `(0, [iota_n, [iota_n, iota_2]]) in pi_n(aut_*(S^2 v S^n), id)` and `g` is the oriented `S^1`-bundle for a generator `xi in H^2(E; Z) ~= Z`. By Becker-Gottlieb vanishing for vector fields (`Prop prop:BG_circle`), `g^! = 0`, whereas `(f o g)^!` is nontrivial on `H^{n+1}(E_xi; Q) -> H^{n+1}(S^{n+1}; Q)`.
  - **`C_infty`-Transfer & Berglund Holonomy (`Prop prop:transfer_circle_composite`, `Prop prop:Berglund`):** Shows `(f o g)^!` factors through the Gysin map `H^*(E_xi; Q) -> H^{*-1}(E; Q)` followed by `sx |-> -(-1)^{deg sx} tr_{s S}_k(mu_3^S(sx, -, s alpha))`, which evaluates to `+- z^v` using the iterated Whitehead derivation `theta(s^{-1} y_n) = [s^{-1} y_n, [s^{-1} y_n, s^{-1} y_2]]`.
- **Verification:** `verify_becker_gottlieb_nonfunctorial_cinf.py` + `BeckerGottliebNonfunctorialCinf.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).
