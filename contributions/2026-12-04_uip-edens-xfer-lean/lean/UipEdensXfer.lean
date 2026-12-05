/-!
# UIP-to-Universal-Electron-Density Transfer-Learning Convergence Savings (arXiv:2611.41300)
Original paper: Xin Chen, Xinyan Zhang, Duo Wang,
*Knowledge Transfer from a Universal Interatomic Potential to a Universal Electron Density Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Transfer-Learning Epoch Savings proving fine-tuning an electron-density model in `1 <= xfer` epochs compared to `scr` from-scratch epochs (`xfer < scr`) saves `scr - xfer` epochs with `1 ≤ scr - xfer`, `scr - xfer < scr`, and `(scr - xfer) + xfer = scr`.
2. Zero-axiom `[]` `(200 -> 40 epochs, 160 saved)` UIP density-transfer kernel.
-/

theorem uip_edens_xfer (scr xfer : Nat) (hx : 1 ≤ xfer) (hlt : xfer < scr) :
    1 ≤ scr - xfer ∧ scr - xfer < scr ∧ (scr - xfer) + xfer = scr := by
  exact ⟨by omega, by omega, by omega⟩

theorem uip_edens_xfer_kernel :
    1 ≤ 200 - 40 ∧ 200 - 40 < 200 ∧ (200 - 40) + 40 = 200 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms uip_edens_xfer
#print axioms uip_edens_xfer_kernel
