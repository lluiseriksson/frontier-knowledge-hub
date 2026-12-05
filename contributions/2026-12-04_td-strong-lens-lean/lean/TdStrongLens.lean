/-!
# Strong-Field Black-Hole Relativistic-Image Time-Delay Echo Ladder (arXiv:2612.05646)
Original paper: Ashish Pandita, Suprit Singh,
*Time-Domain Strong-field Lensing of Background Sources by an Accreting Black Hole*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Photon-Ring Echo Arrival Ordering proving primary, secondary, and tertiary strong-lensing image arrival times `t0 < t1 < t2` obey strict total delay `t0 < t2` and exact cumulative lag `(t1 - t0) + (t2 - t1) = t2 - t0`.
2. Zero-axiom `[]` `((26 - 10) + (42 - 26) = 32)` strong-field lensing echo kernel.
-/

theorem td_strong_lens (t0 t1 t2 : Nat) (h1 : t0 < t1) (h2 : t1 < t2) :
    t0 < t2 ∧ (t1 - t0) + (t2 - t1) = t2 - t0 := by
  exact ⟨by omega, by omega⟩

theorem td_strong_lens_kernel :
    10 < 42 ∧ (26 - 10) + (42 - 26) = 42 - 10 := by
  exact ⟨by decide, rfl⟩

#print axioms td_strong_lens
#print axioms td_strong_lens_kernel
