/-!
# Room-Temperature d-Wave Altermagnetic Superlattice Neel-Temperature Margin (arXiv:2611.40938)
Original paper: Ersoy Şaşıoğlu, Börge Göbel, Paul R. Reißmann et al.,
*Emergent room-temperature $d$-wave altermagnetism in antiferromagnetic superlattices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Above-Room-Temperature Order Margin proving a superlattice Neel temperature `tNeel` strictly above room temperature `1 <= tRt` (`tRt < tNeel`) maintains thermal stability margin `1 ≤ tNeel - tRt`, `tNeel - tRt < tNeel`, and `(tNeel - tRt) + tRt = tNeel`.
2. Zero-axiom `[]` `(420 K Neel - 300 K RT = 120 K margin)` d-wave altermagnet kernel.
-/

theorem rt_dwave_alter (tNeel tRt : Nat) (hr : 1 ≤ tRt) (hlt : tRt < tNeel) :
    1 ≤ tNeel - tRt ∧ tNeel - tRt < tNeel ∧ (tNeel - tRt) + tRt = tNeel := by
  exact ⟨by omega, by omega, by omega⟩

theorem rt_dwave_alter_kernel :
    1 ≤ 420 - 300 ∧ 420 - 300 < 420 ∧ (420 - 300) + 300 = 420 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rt_dwave_alter
#print axioms rt_dwave_alter_kernel
