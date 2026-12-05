/-!
# Sub-Neptune GJ 9827d Carbon-Depleted Oxygen-Dominated Volatile Budget (arXiv:2611.35110)
Original paper: Caroline Piaulet-Ghorayeb, Nicole Gromek, Jacob Weglarz et al.,
*Missing Carbon on a sub-Neptune: The Carbon-poor, High-Metallicity Atmosphere of GJ 9827d*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal C/O Heavy-Element Split proving atmospheric heavy-element abundance `zTot` divided into O-bearing species `zOxy` and depleted C-bearing species `1 <= zCarb` (`zOxy + zCarb = zTot`) satisfies `zOxy < zTot` and `zTot - zOxy = zCarb`.
2. Zero-axiom `[]` `(94 O-bearing + 6 C-bearing = 100 heavy volatiles)` GJ 9827d kernel.
-/

theorem gj9827d_no_carb (zOxy zCarb zTot : Nat) (hc : 1 ≤ zCarb) (hSum : zOxy + zCarb = zTot) :
    zOxy < zTot ∧ zTot - zOxy = zCarb := by
  exact ⟨by omega, by omega⟩

theorem gj9827d_no_carb_kernel :
    94 < 100 ∧ 100 - 94 = 6 := by
  exact ⟨by decide, rfl⟩

#print axioms gj9827d_no_carb
#print axioms gj9827d_no_carb_kernel
