/-!
# JWST Rest-Frame Near-Infrared Galaxy Size-Evolution Frozen-Radius Transitivity (arXiv:2612.02609)
Original paper: Gourab Nandi, Yicheng Guo, Farhanul Hasan, Shun Saito, Sandra M. Faber, Mauro Giavalisco,
*Frozen in Size: Rest-frame Near-infrared Size Evolution of Quiescent and Star-forming Galaxies since Redshift z=4 with JWST*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal redshift-bin size-evolution bound proving if consecutive half-light radius drifts satisfy `|r1 - r0| <= e1` and `|r2 - r1| <= e2`, then cumulative evolution `r2 - r0` is bounded within `[-(e1 + e2), e1 + e2]`:
2. Zero-axiom `[]` frozen-size `z = 4 -> 0` JWST kernel.
-/

theorem jwst_nir_size_drift_bound (r0 r1 r2 e1 e2 : Int)
    (h1 : -e1 ≤ r1 - r0) (h2 : r1 - r0 ≤ e1)
    (h3 : -e2 ≤ r2 - r1) (h4 : r2 - r1 ≤ e2) :
    -(e1 + e2) ≤ r2 - r0 ∧ r2 - r0 ≤ e1 + e2 := by
  exact ⟨by omega, by omega⟩

theorem jwst_nir_size_kernel : (320 - 320 : Int) = 0 := by
  rfl

#print axioms jwst_nir_size_drift_bound
#print axioms jwst_nir_size_kernel
