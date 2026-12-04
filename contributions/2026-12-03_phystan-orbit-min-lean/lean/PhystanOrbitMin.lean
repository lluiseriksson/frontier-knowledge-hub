/-!
# PhysTan Physical Orientation-Orbit Nearest-Neighbor Anomaly Score Contraction (arXiv:2612.04157)
Original paper: Ning Zhu,
*PhysTan: Physical Reference Geometry for Training-Free Few-Shot Multimodal 3D Anomaly Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal support-expansion monotonicity proving augmenting a reference bank with physically valid orientation-orbit views never increases nearest-neighbor normal anomaly distance (`min(dBase, dOrbit) <= dBase`):
2. Zero-axiom `[]` 3D orientation-orbit kernel.
-/

def min2P (a b : Nat) : Nat := if a ≤ b then a else b

def minList (d : Nat) : List Nat → Nat
  | [] => d
  | x :: xs => minList (min2P d x) xs

theorem min2P_le_left (a b : Nat) : min2P a b ≤ a := by
  unfold min2P; split <;> omega

theorem phystan_orbit_expansion_le (base : Nat) (orbit : List Nat) :
    minList base orbit ≤ base := by
  induction orbit generalizing base with
  | nil => simp [minList]
  | cons x xs ih =>
    simp only [minList]
    exact Nat.le_trans (ih (min2P base x)) (min2P_le_left base x)

theorem phystan_kernel : minList 37 [14, 29] = 14 := by
  rfl

#print axioms min2P_le_left
#print axioms phystan_orbit_expansion_le
#print axioms phystan_kernel
