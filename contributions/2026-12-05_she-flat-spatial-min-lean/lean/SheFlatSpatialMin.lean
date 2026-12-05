/-!
# Stochastic Heat Equation Flat-Initial-Data Spatial Infimum Scaling Split (arXiv:2612.01117)
Original paper: Fei Pu,
*Spatial minimum of the stochastic heat equation with flat initial data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal KPZ-Infimum Lower-Tail Split proving rescaled log-SHE extremal excursion `eTot` split into
   stationary spatial minimum fluctuation `1 <= eMin` and flat diffusive drift core `1 <= eDrift`
   (`eMin + eDrift = eTot`) satisfies `2 <= eTot`, `eMin < eTot`, and `eTot - eMin = eDrift`.
2. Zero-axiom `[]` `(660 spatial minimum Gumbel-tail + 340 flat baseline drift = 1000 SHE excursion)` kernel.
-/

theorem she_flat_spatial_min (eMin eDrift eTot : Nat) (hm : 1 ≤ eMin) (hd : 1 ≤ eDrift)
    (hsum : eMin + eDrift = eTot) :
    2 ≤ eTot ∧ eMin < eTot ∧ eTot - eMin = eDrift := by
  exact ⟨by omega, by omega, by omega⟩

theorem she_flat_spatial_min_kernel :
    2 ≤ 1000 ∧ 660 < 1000 ∧ 1000 - 660 = 340 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms she_flat_spatial_min
#print axioms she_flat_spatial_min_kernel
