/-!
# Self-Normalized Occupancy Routing Convex-Routing Bound (arXiv:2612.05201)
Original paper: Chaofan Pan, Jiafen Liu, Xiangyu Jiang, Zhiyong Li, Wei Wei, Xin Yang,
*Similarity Is Not Recurrence: Self-Normalized Occupancy Routing for Continual Offline Navigation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Self-Normalized Routing Monotonicity proving combining two policy experts with occupancy weights `w1 + w2 = Z` and ordered returns `r1 <= r2` bounds routed return `Z * r1 <= w1 * r1 + w2 * r2 <= Z * r2`:
2. Zero-axiom `[]` `(w1 = 20, w2 = 30, Z = 50, r1 = 40, r2 = 80)` occupancy-routing kernel.
-/

theorem occ_route_nav (w1 w2 Z r1 r2 : Nat)
    (hZ : w1 + w2 = Z) (hR : r1 ≤ r2) :
    Z * r1 ≤ w1 * r1 + w2 * r2 ∧ w1 * r1 + w2 * r2 ≤ Z * r2 := by
  have h1 : Z * r1 = w1 * r1 + w2 * r1 := by rw [← hZ, Nat.add_mul]
  have h2 : Z * r2 = w1 * r2 + w2 * r2 := by rw [← hZ, Nat.add_mul]
  have hL : w2 * r1 ≤ w2 * r2 := Nat.mul_le_mul_left w2 hR
  have hU : w1 * r1 ≤ w1 * r2 := Nat.mul_le_mul_left w1 hR
  exact ⟨by omega, by omega⟩

theorem occ_route_kernel :
    50 * 40 ≤ 20 * 40 + 30 * 80 ∧ 20 * 40 + 30 * 80 ≤ 50 * 80 := by
  exact ⟨by decide, by decide⟩

#print axioms occ_route_nav
#print axioms occ_route_kernel
