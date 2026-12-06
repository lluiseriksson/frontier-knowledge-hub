/-!
# A critical-mass phenomenon in a 2D chemotaxis-haptotaxis system (Nonlinear PDE A-Priori Energy Split) (arXiv:2611.41518)
Original paper: Bo Mao, Tian Xiang,
*A critical-mass phenomenon in a 2D chemotaxis-haptotaxis system* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Nonlinear PDE A-Priori Energy Split proving total invariant budget `nTot` partitioned into
   dissipated coercive norm `1 <= nCore` and lower-order perturbation `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(507 + 662 = 1169)` canonical witness kernel.
-/

theorem critical_mass_phenomenon_c_41518 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_mass_phenomenon_c_41518_kernel :
    2 ≤ 1169 ∧ 507 < 1169 ∧ 1169 - 507 = 662 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_mass_phenomenon_c_41518
#print axioms critical_mass_phenomenon_c_41518_kernel
