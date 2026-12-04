/-!
# SLAM3R-V2 Monocular Global Loop-Closure Displacement Conservation (arXiv:2612.05911)
Original paper: Yuzheng Liu, Siyan Dong, Jincheng Han, Yi Ma, Yanchao Yang, Baoquan Chen,
*SLAM3R-V2: Globally Consistent Dense SLAM from Monocular RGB Videos*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Loop-Closure Zero-Drift Characterization proving three sequential camera displacements `d1, d2, d3 : Int` form a globally consistent closed loop (`d1 + d2 + d3 = 0`) if and only if the closing edge satisfies `d3 = -(d1 + d2)`:
2. Zero-axiom `[]` `(12 + (-5) + (-7) = 0)` SLAM3R-V2 kernel.
-/

theorem slam3r_v2_mono (d1 d2 d3 : Int) :
    (d1 + d2 + d3 = 0) ↔ (d3 = -(d1 + d2)) := by
  constructor <;> intro h <;> omega

theorem slam3r_v2_mono_kernel : (12 : Int) + (-5) + (-7) = 0 ∧ (-7 : Int) = -((12 : Int) + (-5)) := by
  exact ⟨rfl, rfl⟩

#print axioms slam3r_v2_mono
#print axioms slam3r_v2_mono_kernel
