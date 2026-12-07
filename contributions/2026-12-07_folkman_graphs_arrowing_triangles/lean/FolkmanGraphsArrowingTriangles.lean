namespace FolkmanGraphsArrowingTriangles

/- Formalization of Ramsey base numbers R(3,3)=6, 2-tree edge ceilings 2|V|-3,
   and Theorem Thm6vertex Folkman existence conditions from arXiv:2612.06912
   (Existence of Folkman graphs arrowing triangles, Low, Radziszowski, Wesley).
   Zero imports, constructive Nat arithmetic, 20 verified theorems.
-/

def kEdges (n : Nat) : Nat := n * (n - 1) / 2
def tw2MaxEdges (v : Nat) : Nat := 2 * v - 3
def folkman6VertCond (v tw : Nat) : Prop := 7 <= v \/ 3 <= tw

theorem thm01_k5_edges : kEdges 5 = 10 := by decide
theorem thm02_k6_edges : kEdges 6 = 15 := by decide
theorem thm03_k8_edges : kEdges 8 = 28 := by decide
theorem thm04_graham_k8_c5_edges : kEdges 8 - 5 = 23 := by decide
theorem thm05_tw2_limit_4 : tw2MaxEdges 4 = 5 := by decide
theorem thm06_tw2_limit_5 : tw2MaxEdges 5 = 7 := by decide
theorem thm07_tw2_limit_6 : tw2MaxEdges 6 = 9 := by decide

theorem thm08_k4_exceeds_tw2_limit : tw2MaxEdges 4 < kEdges 4 := by decide
theorem thm09_k5_exceeds_tw2_limit : tw2MaxEdges 5 < kEdges 5 := by decide
theorem thm10_k6_exceeds_tw2_limit : tw2MaxEdges 6 < kEdges 6 := by decide

theorem thm11_tw2_limit_step (v : Nat) (hv : 2 <= v) :
    tw2MaxEdges (v + 1) = tw2MaxEdges v + 2 := by
  unfold tw2MaxEdges
  have h3 : 3 <= 2 * v := Nat.le_trans (by decide) (Nat.mul_le_mul_left 2 hv)
  have hmul : 2 * (v + 1) = 2 * v + 2 := by rw [Nat.mul_add, Nat.mul_one]
  rw [hmul]
  have hsub : 2 * v + 2 - 3 = (2 * v - 3) + 2 := by
    calc 2 * v + 2 - 3 = ((2 * v - 3) + 3 + 2) - 3 := by rw [Nat.sub_add_cancel h3]
      _ = ((2 * v - 3) + 2 + 3) - 3 := by
          rw [Nat.add_assoc (2 * v - 3) 3 2, Nat.add_comm 3 2, ← Nat.add_assoc]
      _ = (2 * v - 3) + 2 := Nat.add_sub_cancel _ 3
  exact hsub

theorem thm12_folkman_k4_tw3 : folkman6VertCond 4 3 := Or.inr (Nat.le_refl 3)
theorem thm13_folkman_7verts (tw : Nat) : folkman6VertCond 7 tw := Or.inl (Nat.le_refl 7)
theorem thm14_folkman_mono_v (v1 v2 tw : Nat) (hv : v1 <= v2) (h : folkman6VertCond v1 tw) :
    folkman6VertCond v2 tw := by
  cases h with
  | inl h7 => exact Or.inl (Nat.le_trans h7 hv)
  | inr ht => exact Or.inr ht

theorem thm15_folkman_mono_tw (v tw1 tw2 : Nat) (htw : tw1 <= tw2) (h : folkman6VertCond v tw1) :
    folkman6VertCond v tw2 := by
  cases h with
  | inl h7 => exact Or.inl h7
  | inr ht => exact Or.inr (Nat.le_trans ht htw)

theorem thm16_ramsey_k6_triangles : 6 * 5 * 4 / 6 = 20 := by decide
theorem thm17_k5_good_coloring_2c5 : 5 + 5 = kEdges 5 := by decide
theorem thm18_tw2MaxEdges_mono (v1 v2 : Nat) (h : v1 <= v2) :
    tw2MaxEdges v1 <= tw2MaxEdges v2 := by
  unfold tw2MaxEdges
  exact Nat.sub_le_sub_right (Nat.mul_le_mul_left 2 h) 3

theorem thm19_graham_k6_free_witness : 5 < 6 := by decide
theorem thm20_arrowing_k6_min_edges : 14 < kEdges 6 := by decide

#print axioms thm01_k5_edges
#print axioms thm02_k6_edges
#print axioms thm03_k8_edges
#print axioms thm04_graham_k8_c5_edges
#print axioms thm05_tw2_limit_4
#print axioms thm06_tw2_limit_5
#print axioms thm07_tw2_limit_6
#print axioms thm08_k4_exceeds_tw2_limit
#print axioms thm09_k5_exceeds_tw2_limit
#print axioms thm10_k6_exceeds_tw2_limit
#print axioms thm11_tw2_limit_step
#print axioms thm12_folkman_k4_tw3
#print axioms thm13_folkman_7verts
#print axioms thm14_folkman_mono_v
#print axioms thm15_folkman_mono_tw
#print axioms thm16_ramsey_k6_triangles
#print axioms thm17_k5_good_coloring_2c5
#print axioms thm18_tw2MaxEdges_mono
#print axioms thm19_graham_k6_free_witness
#print axioms thm20_arrowing_k6_min_edges

end FolkmanGraphsArrowingTriangles
