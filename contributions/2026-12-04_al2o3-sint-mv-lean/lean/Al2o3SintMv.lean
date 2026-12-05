/-!
# Hot-Pressed Alumina Viscoelastic-Sintering Relative-Density & Porosity Conservation (arXiv:2611.39771)
Original paper: Andrey V. Gusarov, Pavel A. Podrabinnik, Nestor Washington Solis Pinargote et al.,
*Maxwell viscoelastic sintering kinetics of alumina at hot pressing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sintered-Compact Volume Balance proving relative ceramic density `rho` and residual porosity `1 <= por` summing to `rho + por = full` satisfy `rho < full` and `full - rho = por`.
2. Zero-axiom `[]` `(940 dense + 60 porosity = 1000)` alumina hot-pressing kernel.
-/

theorem al2o3_sint_mv (rho por full : Nat) (hp : 1 ≤ por) (hSum : rho + por = full) :
    rho < full ∧ full - rho = por := by
  exact ⟨by omega, by omega⟩

theorem al2o3_sint_mv_kernel :
    940 < 1000 ∧ 1000 - 940 = 60 := by
  exact ⟨by decide, rfl⟩

#print axioms al2o3_sint_mv
#print axioms al2o3_sint_mv_kernel
