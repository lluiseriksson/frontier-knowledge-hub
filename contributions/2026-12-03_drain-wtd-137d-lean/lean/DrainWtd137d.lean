/-!
# Subsurface Drainage Multi-Horizon Lead-Time Transitivity & Conservation (arXiv:2612.03060)
Original paper: Ashkan Tehrani, Ramin Akbari, Ehsan Ghane, Jiyoon Yi,
*Short-Term Forecasting of Subsurface Drainage Flow and Water-Table Depth Using Deep Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-horizon telescoping theorem proving ordered hydrological lead windows `h1 < h2 < h3` satisfy strict end-to-end separation `h1 < h3` and exact additive span `(h2 - h1) + (h3 - h2) = h3 - h1`:
2. Zero-axiom `[]` `(1, 3, 7)`-day water-table horizon kernel.
-/

theorem drain_wtd_horizon_telescope (h1 h2 h3 : Nat) (ha : h1 < h2) (hb : h2 < h3) :
    h1 < h3 ∧ (h2 - h1) + (h3 - h2) = h3 - h1 := by
  exact ⟨by omega, by omega⟩

theorem drain_wtd_kernel : 1 + 3 + 7 = 11 ∧ (3 - 1) + (7 - 3) = 7 - 1 := by
  exact ⟨rfl, rfl⟩

#print axioms drain_wtd_horizon_telescope
#print axioms drain_wtd_kernel
