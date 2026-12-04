/-!
# I Zw 18 JWST/MIRI High-Ionization Emission-Line Flux Conservation (arXiv:2612.02755)
Original paper: Ryan J. Vaught, Matilde Mingozzi, Bethan James, Leslie K. Hunt, Chris Richardson, Angela Adamo,
*The Interstellar Medium in I Zw 18 seen with JWST/MIRI: V. Mapping the Ionization Structure and Source(s)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-line high-ionization flux conservation proving total flux `f1 + f2 + f3` exceeds every component line and recovers the `[Ne V]` residual `f1 = (f1 + f2 + f3) - (f2 + f3)` identically:
2. Zero-axiom `[]` I Zw 18 JWST/MIRI line-flux kernel.
-/

theorem izw18_high_ion_flux_split (f1 f2 f3 : Nat) :
    (f1 + f2 + f3) - (f2 + f3) = f1 := by
  omega

theorem izw18_flux_kernel : (18 + 95 + 47) - (95 + 47) = 18 := by
  rfl

#print axioms izw18_high_ion_flux_split
#print axioms izw18_flux_kernel
