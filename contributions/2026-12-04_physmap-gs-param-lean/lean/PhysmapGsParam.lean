/-!
# PhysMap Online 3D-Gaussian Physical-Attribute Additivity (arXiv:2612.01495)
Original paper: Sibaek Lee, Seongbo Ha, Minchul Kang, Kyeongsu Kang, Hyeonwoo Yu,
*PhysMap: Online Gaussian Splatting Mapping of Physical Parameters for Interactive Scenes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gaussian-map attribute accounting proving augmenting `G` 3D Gaussians of `aVis` visual parameters with `aPhys` physical parameters scales total stored parameters by exact additivity (`G * (aVis + aPhys) = G * aVis + G * aPhys`):
2. Zero-axiom `[]` `(100, 14, 4)` PhysMap kernel.
-/

theorem physmap_attr_add (G aVis aPhys : Nat) :
    G * (aVis + aPhys) = G * aVis + G * aPhys := by
  exact Nat.mul_add G aVis aPhys

theorem physmap_kernel : 100 * (14 + 4) = 1800 ∧ 100 * 14 + 100 * 4 = 1800 := by
  exact ⟨rfl, rfl⟩

#print axioms physmap_attr_add
#print axioms physmap_kernel
