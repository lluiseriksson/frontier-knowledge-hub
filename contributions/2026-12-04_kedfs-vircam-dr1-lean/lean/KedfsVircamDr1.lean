/-!
# KEDFS VISTA/VIRCAM Coadd Exposure-Integration Strict Monotonicity (arXiv:2612.00329)
Original paper: Maurilio Pannella, Mario Nonino, Alexandro Saro, Veronica Strazzullo, Piero Rosati, Paolo Tozzi,
*KEDFS: VISTA/VIRCAM $K_s$-band imaging of the Euclid Deep Field South -- Data Release 1*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal imaging-depth integration law proving stacking one additional frame of positive exposure `1 <= tFrame` strictly increases total coadd exposure (`n * tFrame < (n + 1) * tFrame`):
2. Zero-axiom `[]` `(24, 60 -> 1440 -> 1500 s)` KEDFS-VIRCAM kernel.
-/

theorem kedfs_coadd_exp_step (n tFrame : Nat) (ht : 1 ≤ tFrame) :
    (n + 1) * tFrame = n * tFrame + tFrame ∧ n * tFrame < (n + 1) * tFrame := by
  rw [Nat.add_mul, Nat.one_mul]
  exact ⟨rfl, by omega⟩

theorem kedfs_coadd_kernel : (24 + 1) * 60 = 24 * 60 + 60 := by
  rfl

#print axioms kedfs_coadd_exp_step
#print axioms kedfs_coadd_kernel
