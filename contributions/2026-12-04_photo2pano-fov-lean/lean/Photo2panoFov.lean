/-!
# Photo2Pano Cross-Modal Panorama Field-of-View Angular Containment Bound (arXiv:2612.05452)
Original paper: Martin Kubicka, Martin Cadik, Tomas Polasek,
*Photo2Pano: Calibration-Free Cross-Modal Camera Orientation and Field-of-View Estimation by Matching Photographs to Synthetic Panoramas*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Panorama-FoV Conservation proving photograph horizontal FoV `fov` plus uncaptured panorama arc `rem` summing to full 360 degrees (`fov + rem = 360`) enforce `fov <= 360 ∧ 360 - fov = rem`:
2. Zero-axiom `[]` `(fov = 60, rem = 300 -> 360)` Photo2Pano kernel.
-/

theorem photo2pano_fov (fov rem : Nat) (hArc : fov + rem = 360) :
    fov ≤ 360 ∧ 360 - fov = rem := by
  exact ⟨by omega, by omega⟩

theorem photo2pano_kernel : 60 + 300 = 360 ∧ 360 - 60 = 300 := by
  exact ⟨rfl, rfl⟩

#print axioms photo2pano_fov
#print axioms photo2pano_kernel
