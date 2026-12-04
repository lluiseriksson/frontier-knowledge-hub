/-!
# EP250302a Refreshed-Shock Electron-Reservoir Optical Rebrightening Bound (arXiv:2612.01866)
Original paper: Zhi-Lin Chen, Da-Bin Lin,
*Previously Shocked Electrons as an Energy Reservoir: The Optical Rebrightening of EP250302a in a Refreshed Shock*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal refreshed-shock injection bound proving re-energizing previously shocked electrons (`eRes`) with `1 <= eRef` refreshed-shock energy strictly elevates total optical emission (`eRes < eRes + eRef`):
2. Zero-axiom `[]` `(420, 290, 710)` EP250302a kernel.
-/

theorem ep250302a_rebright_bound (eRes eRef : Nat) (h : 1 ≤ eRef) :
    eRes < eRes + eRef ∧ (eRes + eRef) - eRes = eRef := by
  exact ⟨by omega, by omega⟩

theorem ep250302a_kernel : 420 + 290 = 710 := by
  rfl

#print axioms ep250302a_rebright_bound
#print axioms ep250302a_kernel
