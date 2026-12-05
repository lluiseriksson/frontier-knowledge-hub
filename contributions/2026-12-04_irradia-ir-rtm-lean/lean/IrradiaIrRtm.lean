/-!
# IRRADIA Hyperspectral Infrared Radiative-Transfer Emulation Speedup (arXiv:2612.05495)
Original paper: Simone Raciti, Michele Martinazzo, Giovanni De Cillis, Alberto Ortolani, Cristina Sgattoni, Stefano Della Fera, Tiziano Maestri, Guido Masiello, Alberto Carrassi,
*IRRADIA: an Attention-based Neural emulation of Infrared Radiative Transfer Model for hyperspectral sensors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hyperspectral Channel Acceleration proving neural emulator cost `tNN < tRTM` across `1 <= nCh` infrared channels strictly cuts total radiance synthesis cost `nCh * tNN < nCh * tRTM` by exact savings `nCh * (tRTM - tNN)`.
2. Zero-axiom `[]` `(8461 * 2 + 8461 * 118 = 8461 * 120)` IRRADIA kernel.
-/

theorem irradia_ir_rtm (nCh tNN tRTM : Nat) (hC : 1 ≤ nCh) (hT : tNN < tRTM) :
    nCh * tNN < nCh * tRTM ∧ nCh * tNN + nCh * (tRTM - tNN) = nCh * tRTM := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hT (by omega), ?_⟩
  have h1 : tNN + (tRTM - tNN) = tRTM := by omega
  calc nCh * tNN + nCh * (tRTM - tNN)
      = nCh * (tNN + (tRTM - tNN)) := (Nat.mul_add nCh tNN (tRTM - tNN)).symm
    _ = nCh * tRTM := by rw [h1]

theorem irradia_ir_rtm_kernel :
    8461 * 2 < 8461 * 120 ∧ 8461 * 2 + 8461 * (120 - 2) = 8461 * 120 := by
  exact ⟨by decide, rfl⟩

#print axioms irradia_ir_rtm
#print axioms irradia_ir_rtm_kernel
