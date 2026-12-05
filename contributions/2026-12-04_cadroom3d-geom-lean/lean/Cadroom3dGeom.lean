/-!
# CADRoom3D Shared-Geometry Room-Object Instancing Vertex Savings (arXiv:2612.06233)
Original paper: Can Gümeli, Weihang Li, Luca Collorone, Benjamin Busam,
*CADRoom3D: One Image, Shared Geometry, Structured Rooms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Canonical-Mesh Instancing Savings proving sharing one canonical CAD mesh (`1 <= vMesh` vertices) across `K >= 2` repeated room objects strictly saves `(K - 1) * vMesh` vertices (`vMesh < K * vMesh`):
2. Zero-axiom `[]` `(4000 + 5 * 4000 = 6 * 4000)` CADRoom3D kernel.
-/

theorem cadroom3d_geom (K vMesh : Nat) (hK : 2 ≤ K) (hV : 1 ≤ vMesh) :
    vMesh < K * vMesh ∧ vMesh + (K - 1) * vMesh = K * vMesh := by
  have h1 : 1 * vMesh < K * vMesh := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : vMesh + (K - 1) * vMesh = K * vMesh := by
    calc vMesh + (K - 1) * vMesh = 1 * vMesh + (K - 1) * vMesh := by rw [Nat.one_mul]
    _ = (1 + (K - 1)) * vMesh := by rw [← Nat.add_mul]
    _ = K * vMesh := by rw [Nat.add_comm 1 (K - 1), Nat.sub_add_cancel (by omega)]
  exact ⟨h1, h2⟩

theorem cadroom3d_geom_kernel : 4000 < 6 * 4000 ∧ 4000 + (6 - 1) * 4000 = 6 * 4000 := by
  exact ⟨by decide, rfl⟩

#print axioms cadroom3d_geom
#print axioms cadroom3d_geom_kernel
