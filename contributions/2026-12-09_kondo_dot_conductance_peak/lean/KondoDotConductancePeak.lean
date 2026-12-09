/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11011
  Fossion et al. — Kondo Quantum Dot Landauer Coupling Symmetry & S-Matrix Unitarity
  (20 theorems, Init-only).
-/

namespace KondoDotConductancePeak

def landauerDen (gl gr : Int) : Int := (gl + gr) * (gl + gr)

def landauerNum (gl gr : Int) : Int := 4 * (gl * gr)

def asymGap (gl gr : Int) : Int := landauerDen gl gr - landauerNum gl gr

def unitDetNum (gl gr sinSq cosSq : Int) : Int :=
  gl * gl + gr * gr + 2 * (gl * gr) * (cosSq - sinSq) + 4 * (gl * gr) * sinSq

theorem kd_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem landauerDen_expand (gl gr : Int) :
    landauerDen gl gr = gl * gl + gr * gr + 2 * (gl * gr) := by
  unfold landauerDen
  rw [Int.add_mul gl gr (gl + gr), Int.mul_add gl gl gr, Int.mul_add gr gl gr, Int.mul_comm gr gl]
  rw [Int.add_assoc (gl * gl) (gl * gr) (gl * gr + gr * gr), <- Int.add_assoc (gl * gr) (gl * gr) (gr * gr)]
  rw [Int.add_comm (gl * gr + gl * gr) (gr * gr), <- Int.add_assoc (gl * gl) (gr * gr) (gl * gr + gl * gr)]
  rw [<- Int.two_mul (gl * gr)]

theorem kd_sqSub_expand (a b : Int) : (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
  rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem asymGap_factored (gl gr : Int) : asymGap gl gr = (gl - gr) * (gl - gr) := by
  unfold asymGap landauerNum
  rw [landauerDen_expand, kd_sqSub_expand]
  rw [@Int.sub_eq_add_neg (gl * gl + gr * gr + 2 * (gl * gr)) (4 * (gl * gr))]
  rw [Int.add_assoc (gl * gl + gr * gr) (2 * (gl * gr)) (-(4 * (gl * gr)))]
  have h24 : 2 * (gl * gr) + -(4 * (gl * gr)) = -(2 * (gl * gr)) := by
    have h4 : 4 * (gl * gr) = 2 * (gl * gr) + 2 * (gl * gr) := by
      have h2 : (4 : Int) = 2 + 2 := rfl
      rw [h2, Int.add_mul 2 2 (gl * gr)]
    rw [h4, @Int.neg_add (2 * (gl * gr)) (2 * (gl * gr)), <- Int.add_assoc (2 * (gl * gr)) (-(2 * (gl * gr))) (-(2 * (gl * gr)))]
    rw [Int.add_right_neg, Int.zero_add]
  rw [h24, <- @Int.sub_eq_add_neg (gl * gl + gr * gr) (2 * (gl * gr))]

theorem asymGap_nonneg (gl gr : Int) : 0 <= asymGap gl gr := by
  rw [asymGap_factored]
  exact kd_sq_nonneg (gl - gr)

theorem landauer_le_one (gl gr : Int) : landauerNum gl gr <= landauerDen gl gr :=
  Int.le_of_sub_nonneg (asymGap_nonneg gl gr)

theorem landauer_peak_symm (g : Int) : asymGap g g = 0 := by
  rw [asymGap_factored, Int.sub_self, Int.mul_zero]

theorem landauerNum_at_peak (g : Int) : landauerNum g g = landauerDen g g := by
  have h := landauer_peak_symm g
  unfold asymGap at h
  exact (Int.sub_eq_zero.mp h).symm

theorem landauerDen_nonneg (gl gr : Int) : 0 <= landauerDen gl gr := by
  unfold landauerDen
  exact kd_sq_nonneg (gl + gr)

theorem landauerNum_nonneg {gl gr : Int} (hl : 0 <= gl) (hr : 0 <= gr) : 0 <= landauerNum gl gr := by
  unfold landauerNum
  exact Int.mul_nonneg (by decide) (Int.mul_nonneg hl hr)

theorem landauerNum_swap (gl gr : Int) : landauerNum gr gl = landauerNum gl gr := by
  unfold landauerNum
  rw [Int.mul_comm gr gl]

theorem landauerDen_swap (gl gr : Int) : landauerDen gr gl = landauerDen gl gr := by
  unfold landauerDen
  rw [Int.add_comm gr gl]

theorem asymGap_swap (gl gr : Int) : asymGap gr gl = asymGap gl gr := by
  unfold asymGap
  rw [landauerDen_swap, landauerNum_swap]

theorem landauerDen_scale (c gl gr : Int) :
    landauerDen (c * gl) (c * gr) = c * c * landauerDen gl gr := by
  unfold landauerDen
  rw [<- Int.mul_add c gl gr]
  rw [Int.mul_assoc c (gl + gr) (c * (gl + gr)), Int.mul_comm (gl + gr) (c * (gl + gr))]
  rw [Int.mul_assoc c (gl + gr) (gl + gr), <- Int.mul_assoc c c ((gl + gr) * (gl + gr))]

theorem landauerNum_scale (c gl gr : Int) :
    landauerNum (c * gl) (c * gr) = c * c * landauerNum gl gr := by
  unfold landauerNum
  have hm : (c * gl) * (c * gr) = c * c * (gl * gr) := by
    rw [Int.mul_assoc c gl (c * gr), Int.mul_comm gl (c * gr), Int.mul_assoc c gr gl, Int.mul_comm gr gl]
    rw [<- Int.mul_assoc c c (gl * gr)]
  rw [hm, <- Int.mul_assoc 4 (c * c) (gl * gr), Int.mul_comm 4 (c * c), Int.mul_assoc (c * c) 4 (gl * gr)]

theorem asymGap_scale (c gl gr : Int) : asymGap (c * gl) (c * gr) = c * c * asymGap gl gr := by
  unfold asymGap
  rw [landauerDen_scale, landauerNum_scale, <- Int.mul_sub (c * c) (landauerDen gl gr) (landauerNum gl gr)]

theorem landauer_plus_gap (gl gr : Int) : landauerNum gl gr + asymGap gl gr = landauerDen gl gr := by
  unfold asymGap
  rw [Int.add_comm (landauerNum gl gr) _, Int.sub_add_cancel]

theorem unitDetNum_id (gl gr sinSq cosSq : Int) :
    unitDetNum gl gr sinSq cosSq =
      gl * gl + gr * gr + 2 * (gl * gr) * (sinSq + cosSq) := by
  unfold unitDetNum
  rw [Int.add_assoc (gl * gl + gr * gr) (2 * (gl * gr) * (cosSq - sinSq)) (4 * (gl * gr) * sinSq)]
  have hmid : 2 * (gl * gr) * (cosSq - sinSq) + 4 * (gl * gr) * sinSq =
      2 * (gl * gr) * (sinSq + cosSq) := by
    rw [Int.mul_sub (2 * (gl * gr)) cosSq sinSq]
    have h4 : 4 * (gl * gr) * sinSq = 2 * (gl * gr) * sinSq + 2 * (gl * gr) * sinSq := by
      have h2 : (4 : Int) = 2 + 2 := rfl
      rw [h2, Int.add_mul 2 2 (gl * gr), Int.add_mul (2 * (gl * gr)) (2 * (gl * gr)) sinSq]
    rw [h4, @Int.sub_eq_add_neg (2 * (gl * gr) * cosSq) (2 * (gl * gr) * sinSq)]
    rw [Int.add_assoc (2 * (gl * gr) * cosSq) (-(2 * (gl * gr) * sinSq)) (2 * (gl * gr) * sinSq + 2 * (gl * gr) * sinSq)]
    rw [<- Int.add_assoc (-(2 * (gl * gr) * sinSq)) (2 * (gl * gr) * sinSq) (2 * (gl * gr) * sinSq)]
    rw [Int.add_left_neg, Int.zero_add]
    rw [Int.add_comm (2 * (gl * gr) * cosSq) (2 * (gl * gr) * sinSq), <- Int.mul_add (2 * (gl * gr)) sinSq cosSq]
  rw [hmid]

theorem unitDetNum_unitary {gl gr sinSq cosSq : Int} (hu : sinSq + cosSq = 1) :
    unitDetNum gl gr sinSq cosSq = landauerDen gl gr := by
  rw [unitDetNum_id, hu, Int.mul_one, landauerDen_expand]

theorem unitDetNum_zero_sin (gl gr cosSq : Int) :
    unitDetNum gl gr 0 cosSq = gl * gl + gr * gr + 2 * (gl * gr) * cosSq := by
  rw [unitDetNum_id, Int.zero_add]

end KondoDotConductancePeak
