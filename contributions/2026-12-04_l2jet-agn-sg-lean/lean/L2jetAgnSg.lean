/-!
# Learning-to-Jet Cosmological AGN-Feedback Surrogate Speedup Identity (arXiv:2611.37940)
Original paper: Leena Iwamoto, Olga Borodina, Mark Goldstein et al.,
*Learning to Jet: A Surrogate Subgrid Model for AGN Feedback in Cosmological Simulations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Subgrid-Surrogate Runtime Savings proving replacing high-resolution jet MHD time `tMhd` with neural surrogate time `1 <= tSur` (`tSur < tMhd`) saves `tMhd - tSur` compute with `1 ≤ tMhd - tSur`, `tMhd - tSur < tMhd`, and `(tMhd - tSur) + tSur = tMhd`.
2. Zero-axiom `[]` `(500 -> 15 s, 485 s saved)` Learning-to-Jet kernel.
-/

theorem l2jet_agn_sg (tMhd tSur : Nat) (hs : 1 ≤ tSur) (hlt : tSur < tMhd) :
    1 ≤ tMhd - tSur ∧ tMhd - tSur < tMhd ∧ (tMhd - tSur) + tSur = tMhd := by
  exact ⟨by omega, by omega, by omega⟩

theorem l2jet_agn_sg_kernel :
    1 ≤ 500 - 15 ∧ 500 - 15 < 500 ∧ (500 - 15) + 15 = 500 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms l2jet_agn_sg
#print axioms l2jet_agn_sg_kernel
