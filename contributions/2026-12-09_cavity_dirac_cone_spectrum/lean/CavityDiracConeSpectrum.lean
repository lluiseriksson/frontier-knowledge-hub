/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11005
  Feng et al. — Cavity-Mediated Nonlocal Dirac Cone Dispersion & Gap Collapse
  (20 theorems, Init-only).
-/

namespace CavityDiracConeSpectrum

def diracSq (dx dy : Int) : Int := dx * dx + dy * dy

def hfVec (vk g : Int) : Int := vk - g

def traceSq2 (a b : Int) : Int := 2 * (a * a + b * b)

theorem cd_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem cd_sq_zero_eq {x : Int} (hx : x * x = 0) : x = 0 := by
  match x with
  | Int.ofNat 0 => rfl
  | Int.ofNat (k + 1) =>
    have h0 : Int.ofNat ((k + 1) * (k + 1)) = Int.ofNat 0 := hx
    cases h0
  | Int.negSucc k =>
    have hns : Int.negSucc k * Int.negSucc k = Int.ofNat ((k + 1) * (k + 1)) := rfl
    rw [hns] at hx
    cases hx

theorem diracSq_nonneg (dx dy : Int) : 0 <= diracSq dx dy :=
  Int.add_nonneg (cd_sq_nonneg dx) (cd_sq_nonneg dy)

theorem diracSq_comm (dx dy : Int) : diracSq dy dx = diracSq dx dy := by
  unfold diracSq
  exact Int.add_comm (dy * dy) (dx * dx)

theorem diracSq_even (dx dy : Int) : diracSq (-dx) (-dy) = diracSq dx dy := by
  unfold diracSq
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem diracSq_chiral_rot (dx dy : Int) : diracSq (-dy) dx = diracSq dx dy := by
  unfold diracSq
  rw [Int.neg_mul_neg, Int.add_comm]

theorem diracSq_ge_dxSq (dx dy : Int) : dx * dx <= diracSq dx dy := by
  unfold diracSq
  have h := Int.add_le_add_left (cd_sq_nonneg dy) (dx * dx)
  rw [Int.add_zero] at h
  exact h

theorem diracSq_ge_dySq (dx dy : Int) : dy * dy <= diracSq dx dy := by
  unfold diracSq
  have h := Int.add_le_add_right (cd_sq_nonneg dx) (dy * dy)
  rw [Int.zero_add] at h
  exact h

theorem diracSq_zero_node : diracSq 0 0 = 0 := rfl

theorem diracSq_zero_implies_both {dx dy : Int} (hz : diracSq dx dy = 0) :
    dx = 0 /\ dy = 0 := by
  have hxle : dx * dx <= 0 := by
    have h := diracSq_ge_dxSq dx dy
    rw [hz] at h
    exact h
  have hyle : dy * dy <= 0 := by
    have h := diracSq_ge_dySq dx dy
    rw [hz] at h
    exact h
  exact And.intro
    (cd_sq_zero_eq (Int.le_antisymm hxle (cd_sq_nonneg dx)))
    (cd_sq_zero_eq (Int.le_antisymm hyle (cd_sq_nonneg dy)))

theorem diracSq_zero_iff (dx dy : Int) : diracSq dx dy = 0 <-> (dx = 0 /\ dy = 0) := by
  apply Iff.intro
  · exact diracSq_zero_implies_both
  · intro h
    rw [h.1, h.2]
    rfl

theorem diracSq_scale (c dx dy : Int) : diracSq (c * dx) (c * dy) = c * c * diracSq dx dy := by
  unfold diracSq
  have hf : forall x : Int, (c * x) * (c * x) = c * c * (x * x) := by
    intro x
    rw [Int.mul_assoc c x (c * x), Int.mul_comm x (c * x), Int.mul_assoc c x x, <- Int.mul_assoc c c (x * x)]
  rw [hf dx, hf dy, <- Int.mul_add (c * c) (dx * dx) (dy * dy)]

theorem traceSq2_eq_twice (dx dy : Int) : traceSq2 dx dy = 2 * diracSq dx dy := rfl

theorem traceSq2_nonneg (dx dy : Int) : 0 <= traceSq2 dx dy :=
  Int.mul_nonneg (by decide) (diracSq_nonneg dx dy)

theorem hfVec_zero_shift (vk : Int) : hfVec vk 0 = vk := Int.sub_zero vk

theorem hfVec_collapse_eq (vk : Int) : hfVec vk vk = 0 := Int.sub_self vk

theorem diracSq_pos_left {dx dy : Int} (hx : 0 < dx) : 0 < diracSq dx dy :=
  Int.lt_of_lt_of_le (Int.mul_pos hx hx) (diracSq_ge_dxSq dx dy)

theorem diracSq_pos_right {dx dy : Int} (hy : 0 < dy) : 0 < diracSq dx dy :=
  Int.lt_of_lt_of_le (Int.mul_pos hy hy) (diracSq_ge_dySq dx dy)

theorem diracSq_am_bound (dx dy : Int) :
    2 * (dx * dy) <= diracSq dx dy := by
  apply Int.le_of_sub_nonneg
  have hsq : 0 <= (dx - dy) * (dx - dy) := cd_sq_nonneg (dx - dy)
  have hex : diracSq dx dy - 2 * (dx * dy) = (dx - dy) * (dx - dy) := by
    unfold diracSq
    rw [Int.sub_mul dx dy (dx - dy), Int.mul_sub dx dx dy, Int.mul_sub dy dx dy, Int.mul_comm dy dx]
    rw [@Int.sub_eq_add_neg (dx * dx) (dx * dy), @Int.sub_eq_add_neg (dx * dy) (dy * dy)]
    rw [@Int.sub_eq_add_neg (dx * dx + -(dx * dy)) (dx * dy + -(dy * dy)), @Int.neg_add (dx * dy) (-(dy * dy)), Int.neg_neg]
    rw [Int.add_assoc (dx * dx) (-(dx * dy)) (-(dx * dy) + dy * dy), <- Int.add_assoc (-(dx * dy)) (-(dx * dy)) (dy * dy)]
    rw [Int.add_comm (-(dx * dy) + -(dx * dy)) (dy * dy), <- Int.add_assoc (dx * dx) (dy * dy) (-(dx * dy) + -(dx * dy))]
    rw [<- @Int.neg_add (dx * dy) (dx * dy), <- Int.two_mul (dx * dy), <- @Int.sub_eq_add_neg (dx * dx + dy * dy) (2 * (dx * dy))]
  rw [hex]
  exact hsq

theorem diracSq_sum_identity (a b c d : Int) :
    diracSq a b * diracSq c d = diracSq (a * c - b * d) (a * d + b * c) := by
  unfold diracSq
  rw [Int.add_mul (a * a) (b * b) (c * c + d * d)]
  rw [Int.mul_add (a * a) (c * c) (d * d), Int.mul_add (b * b) (c * c) (d * d)]
  rw [Int.sub_mul (a * c) (b * d) (a * c - b * d), Int.mul_sub (a * c) (a * c) (b * d), Int.mul_sub (b * d) (a * c) (b * d)]
  rw [Int.add_mul (a * d) (b * c) (a * d + b * c), Int.mul_add (a * d) (a * d) (b * c), Int.mul_add (b * c) (a * d) (b * c)]
  have hxy : forall x y : Int, (x * y) * (x * y) = (x * x) * (y * y) := by
    intro x y
    rw [Int.mul_assoc x y (x * y), Int.mul_comm y (x * y), Int.mul_assoc x y y, <- Int.mul_assoc x x (y * y)]
  have hcross1 : (a * c) * (b * d) = a * b * (c * d) := by
    rw [Int.mul_assoc a c (b * d), Int.mul_comm c (b * d), Int.mul_assoc b d c, Int.mul_comm d c]
    rw [<- Int.mul_assoc a b (c * d)]
  have hcross2 : (b * d) * (a * c) = a * b * (c * d) := by
    rw [Int.mul_comm (b * d) (a * c), hcross1]
  have hcross3 : (a * d) * (b * c) = a * b * (c * d) := by
    rw [Int.mul_assoc a d (b * c), Int.mul_comm d (b * c), Int.mul_assoc b c d, <- Int.mul_assoc a b (c * d)]
  have hcross4 : (b * c) * (a * d) = a * b * (c * d) := by
    rw [Int.mul_comm (b * c) (a * d), hcross3]
  rw [hxy a c, hxy b d, hxy a d, hxy b c, hcross1, hcross2, hcross3, hcross4]
  have hmid : ((a * a * (c * c) - a * b * (c * d)) - (a * b * (c * d) - b * b * (d * d))) +
      (a * a * (d * d) + a * b * (c * d) + (a * b * (c * d) + b * b * (c * c))) =
      (a * a * (c * c) + a * a * (d * d)) + (b * b * (c * c) + b * b * (d * d)) := by
    have hg : forall p q r s t : Int,
        ((p - t) - (t - q)) + (r + t + (t + s)) = (p + r) + (s + q) := by
      intro p q r s t
      rw [@Int.sub_eq_add_neg p t, @Int.sub_eq_add_neg t q, @Int.sub_eq_add_neg (p + -t) (t + -q)]
      rw [@Int.neg_add t (-q), Int.neg_neg]
      rw [Int.add_assoc p (-t) (-t + q), <- Int.add_assoc (-t) (-t) q, Int.add_comm (-t + -t) q, <- Int.add_assoc p q (-t + -t)]
      rw [Int.add_assoc r t (t + s), <- Int.add_assoc t t s, Int.add_comm (t + t) s, <- Int.add_assoc r s (t + t)]
      rw [Int.add_assoc (p + q) (-t + -t) ((r + s) + (t + t)), Int.add_comm (-t + -t) ((r + s) + (t + t)), Int.add_assoc (r + s) (t + t) (-t + -t)]
      rw [Int.add_assoc t t (-t + -t), <- Int.add_assoc t (-t) (-t), Int.add_right_neg, Int.zero_add, Int.add_right_neg, Int.add_zero]
      rw [Int.add_assoc p q (r + s), Int.add_comm q (r + s), Int.add_assoc r s q, <- Int.add_assoc p r (s + q)]
    exact hg (a * a * (c * c)) (b * b * (d * d)) (a * a * (d * d)) (b * b * (c * c)) (a * b * (c * d))
  exact hmid.symm

end CavityDiracConeSpectrum
