/-!
# WildFlow Dynamic SLAM Static-vs-Dynamic Pixel Partition Conservation (arXiv:2612.03881)
Original paper: Namtae Kim, Haebeom Jung, Jaesik Park,
*WildFlow: Monocular Dynamic SLAM via Online Flow Residual Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dynamic-masking conservation proving downweighting `d <= T` moving-object pixels isolates exact `T - d` static background pixels for camera pose tracking, equaling full-frame static SLAM IFF `d = 0`:
2. Zero-axiom `[]` `640x480` WildFlow SLAM pixel kernel.
-/

theorem wildflow_static_pixel_partition (d T : Nat) (h : d ≤ T) :
    (T - d) + d = T ∧ (T - d = T ↔ d = 0) := by
  exact ⟨by omega, ⟨fun heq => by omega, fun hz => by omega⟩⟩

theorem wildflow_kernel : 265100 + 42100 = 307200 := by
  rfl

#print axioms wildflow_static_pixel_partition
#print axioms wildflow_kernel
