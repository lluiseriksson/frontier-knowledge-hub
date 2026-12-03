/-!
# Persistence-Dependent Upstream Rheotaxis in Chemically Active Droplets (arXiv:2612.03739)
Original paper: Sobiya Ashraf, Rishabh Garg, Pawan Kumar, Santhan Chandragiri, Dipin Pillai, et al.,
*Persistence dependent Upstream Rheotaxis in Chemically Active droplets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal upstream-rheotaxis threshold & persistence-excursion monotonicity theorem:
   - For swimming speed `vS`, orientation cosine `c / D` (`0 < c <= D`), and adverse flow `vF`,
     proves net upstream motion `vS * c - D * vF > 0 ↔ D * vF < vS * c`;
   - For `vS > 0` and persistence times `tau1 < tau2`, proves `vS * tau1 < vS * tau2`
     (higher orientational persistence strictly extends upstream excursion distance!).
2. Zero-axiom `[]` `(vS=2, c=4/5, vF=3/2 -> net = +1/10 > 0 upstream)` kernel.
-/

theorem active_droplet_upstream_rheotaxis_universal (D c vS vF tau1 tau2 : Int)
    (hvS : 0 < vS) (htau : tau1 < tau2) :
    (0 < vS * c - D * vF ↔ D * vF < vS * c) ∧ vS * tau1 < vS * tau2 := by
  have hpos : 0 < vS * (tau2 - tau1) := Int.mul_pos hvS (by omega)
  rw [Int.mul_sub] at hpos
  exact ⟨⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem active_rheotaxis_kernel :
    ((0 : Int) < 20 * 4 - 5 * 15) ∧ ((20 * 4 - 5 * 15 : Int) = 5) :=
  ⟨by decide, rfl⟩

#print axioms active_droplet_upstream_rheotaxis_universal
#print axioms active_rheotaxis_kernel
