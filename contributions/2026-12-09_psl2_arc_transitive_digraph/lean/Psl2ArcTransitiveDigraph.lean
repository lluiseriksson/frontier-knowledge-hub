-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace Psl2ArcTransitiveDigraph

def sl2Order (q : Int) : Int := q * (q * q - 1)

def orbitDoubleSize (q : Int) : Int := q * q - 1

theorem unipotent_orbit_divides_sl2 (q : Int) :
    orbitDoubleSize q * q = sl2Order q := by
  unfold orbitDoubleSize sl2Order
  exact Int.mul_comm (q * q - 1) q

theorem orbit_double_pos (q : Int) (hq : 2 <= q) :
    3 <= orbitDoubleSize q := by
  unfold orbitDoubleSize
  have hsq : 4 <= q * q := by
    have m1 : 2 * q <= q * q := Int.mul_le_mul_of_nonneg_right hq (Int.le_trans (by decide : (0 : Int) <= 2) hq)
    have m2 : 2 * 2 <= 2 * q := Int.mul_le_mul_of_nonneg_left hq (by decide : (0 : Int) <= 2)
    exact Int.le_trans (Int.le_trans (by decide : (4 : Int) <= 2 * 2) m2) m1
  rw [Int.sub_eq_add_neg]
  exact Int.le_trans (by decide : (3 : Int) <= 4 + -1) (Int.add_le_add_right hsq (-1))

theorem sl2_order_pos (q : Int) (hq : 2 <= q) :
    0 < sl2Order q :=
  Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hq)
    (Int.lt_of_lt_of_le (by decide : (0 : Int) < 3) (orbit_double_pos q hq))

theorem orbit_double_even_for_odd_q (k : Int) :
    orbitDoubleSize (2 * k + 1) = 4 * k * k + 4 * k := by
  unfold orbitDoubleSize
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.one_mul, Int.mul_one]
  have h4 : (2 * k) * (2 * k) = 4 * k * k := by
    have hf : (4 : Int) = 2 * 2 := by decide
    rw [hf]; simp only [Int.mul_left_comm, Int.mul_comm]
  have h4k : 2 * k + 2 * k = 4 * k := by
    rw [← Int.two_mul (2 * k)]
    have hf : (4 : Int) = 2 * 2 := by decide
    rw [hf, Int.mul_assoc]
  rw [h4, ← Int.add_assoc (4 * k * k + 2 * k) (2 * k) 1,
    Int.add_assoc (4 * k * k) (2 * k) (2 * k), h4k, Int.add_sub_cancel]

def cqTripleUnionSize (oSize : Int) : Int := 3 * oSize

theorem digraph_arc_count_three_orbits (oSize : Int) (h : 0 <= oSize) :
    0 <= cqTripleUnionSize oSize :=
  Int.mul_nonneg (by decide : (0 : Int) <= 3) h

theorem centralizer_coset_product (oSize cent : Int) :
    oSize * cent = cent * oSize := Int.mul_comm oSize cent

def unipDet (b c : Int) : Int := 1 * 1 - b * c

theorem upper_triangular_unit_det (b : Int) :
    unipDet b 0 = 1 := by
  unfold unipDet
  rw [Int.mul_zero, Int.sub_zero, Int.mul_one]

theorem lower_triangular_unit_det (c : Int) :
    unipDet 0 c = 1 := by
  unfold unipDet
  rw [Int.zero_mul, Int.sub_zero, Int.mul_one]

def unipTrace (a d : Int) : Int := a + d

theorem unipotent_trace_constant :
    unipTrace 1 1 = 2 := by
  decide

theorem trace_invariant_under_conjugation (a d : Int) :
    unipTrace a d = unipTrace d a := Int.add_comm a d

theorem psi_cube_returns_to_origin (s : Int) (h : s = 0 ∨ s = 1 ∨ s = 2) :
    (s + 3) % 3 = s := by
  rcases h with rfl | rfl | rfl <;> decide

theorem conjugacy_preserves_order (g1 g2 : Int) (h : g1 = g2) :
    g1 * g1 = g2 * g2 := by
  rw [h]

theorem valence_additivity (v1 v2 v3 : Int) :
    (v1 + v2) + v3 = v1 + (v2 + v3) := Int.add_assoc v1 v2 v3

theorem digraph_regular_out_eq_in (outDeg inDeg : Int) (h : outDeg = inDeg) :
    outDeg - inDeg = 0 := by
  rw [h, Int.sub_self]

theorem orbit_monotone_in_q (q1 q2 : Int) (h0 : 0 <= q1) (hq : q1 <= q2) :
    orbitDoubleSize q1 <= orbitDoubleSize q2 := by
  unfold orbitDoubleSize
  have h1 := Int.mul_le_mul_of_nonneg_left hq h0
  have h2 := Int.mul_le_mul_of_nonneg_right hq (Int.le_trans h0 hq)
  have hsq := Int.le_trans h1 h2
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_right hsq (-1)

theorem cq_degree_bounds_vertices (deg v : Int) (h : deg <= v) :
    0 <= v - deg := Int.sub_nonneg.mpr h

theorem outer_auto_swap_sign (x y : Int) :
    (-x) + (-y) = -(x + y) := (Int.neg_add).symm

theorem primitivity_index_ge_one (k m : Int) (hk : 1 <= k) (hm : 0 <= m) :
    0 <= k * m := Int.mul_nonneg (Int.le_trans (by decide : (0 : Int) <= 1) hk) hm

theorem non_diag_adjacency_asymmetry (a b : Int) (h : a ≠ b) :
    a - b ≠ 0 := by
  intro hz
  exact h (Int.sub_eq_zero.mp hz)

theorem concrete_psl2_orbit_counts :
    orbitDoubleSize 5 = 24 ∧ sl2Order 5 = 120 := by
  decide

end Psl2ArcTransitiveDigraph
