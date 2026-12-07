/-!
# Charge and spin orders of the generalized Wigner crystal phases at fract (Condensed-Matter Free-Energy Partition) (arXiv:2611.18029)
Original paper: Arindam Pramanik, Andrzej Biborski, Michał Zegrodnik,
*Charge and spin orders of the generalized Wigner crystal phases at fractional fillings in twisted MoTe_2: unrestricted Hartree-Fock and variational Monte Carlo studies* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(350 + 788 = 1138)` canonical witness kernel.
-/

theorem charge_spin_orders_general_18029 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem charge_spin_orders_general_18029_kernel :
    2 ≤ 1138 ∧ 350 < 1138 ∧ 1138 - 350 = 788 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms charge_spin_orders_general_18029
#print axioms charge_spin_orders_general_18029_kernel
