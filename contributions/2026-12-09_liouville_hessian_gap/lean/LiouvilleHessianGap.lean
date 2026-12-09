/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11092
  Nicola de Divitiis — Liouville Block Jacobian Trace & Hessian Spectral Discriminant
  (20 theorems, Init-only).
-/

namespace LiouvilleHessianGap

def hesTrace (a d : Int) : Int := a + d

def hesDet (a b d : Int) : Int := a * d - b * b

def hesDisc (a b d : Int) : Int := hesTrace a d * hesTrace a d - 4 * hesDet a b d

theorem hes_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem hes_sqAdd_expand (a d : Int) : (a + d) * (a + d) = (a * a + d * d) + 2 * (a * d) := by
  rw [Int.add_mul a d (a + d), Int.mul_add a a d, Int.mul_add d a d, Int.mul_comm d a]
  rw [Int.add_assoc (a * a) (a * d) (a * d + d * d), <- Int.add_assoc (a * d) (a * d) (d * d)]
  rw [Int.add_comm (a * d + a * d) (d * d), <- Int.add_assoc (a * a) (d * d) (a * d + a * d)]
  rw [<- Int.two_mul (a * d)]

theorem hes_sqSub_expand (a d : Int) : (a - d) * (a - d) = (a * a + d * d) - 2 * (a * d) := by
  rw [Int.sub_mul a d (a - d), Int.mul_sub a a d, Int.mul_sub d a d, Int.mul_comm d a]
  rw [@Int.sub_eq_add_neg (a * a) (a * d), @Int.sub_eq_add_neg (a * d) (d * d)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * d)) (a * d + -(d * d)), @Int.neg_add (a * d) (-(d * d)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * d)) (-(a * d) + d * d), <- Int.add_assoc (-(a * d)) (-(a * d)) (d * d)]
  rw [Int.add_comm (-(a * d) + -(a * d)) (d * d), <- Int.add_assoc (a * a) (d * d) (-(a * d) + -(a * d))]
  rw [<- @Int.neg_add (a * d) (a * d), <- Int.two_mul (a * d), <- @Int.sub_eq_add_neg (a * a + d * d) (2 * (a * d))]

theorem hes_det4_plus_disc (a b d : Int) :
    4 * hesDet a b d + ((a - d) * (a - d) + 4 * (b * b)) = hesTrace a d * hesTrace a d := by
  unfold hesDet hesTrace
  rw [Int.mul_sub 4 (a * d) (b * b), @Int.sub_eq_add_neg (4 * (a * d)) (4 * (b * b))]
  rw [Int.add_assoc (4 * (a * d)) (-(4 * (b * b))) ((a - d) * (a - d) + 4 * (b * b))]
  rw [Int.add_comm ((a - d) * (a - d)) (4 * (b * b)), <- Int.add_assoc (-(4 * (b * b))) (4 * (b * b)) ((a - d) * (a - d))]
  rw [Int.add_left_neg, Int.zero_add]
  rw [hes_sqSub_expand a d, hes_sqAdd_expand a d]
  rw [@Int.sub_eq_add_neg (a * a + d * d) (2 * (a * d)), Int.add_comm (a * a + d * d) (-(2 * (a * d)))]
  rw [<- Int.add_assoc (4 * (a * d)) (-(2 * (a * d))) (a * a + d * d)]
  have h42 : 4 * (a * d) + -(2 * (a * d)) = 2 * (a * d) := by
    have ht : (4 : Int) = 2 + 2 := rfl
    rw [ht, Int.add_mul 2 2 (a * d), Int.add_assoc (2 * (a * d)) (2 * (a * d)) (-(2 * (a * d)))]
    rw [Int.add_right_neg, Int.add_zero]
  rw [h42, Int.add_comm (2 * (a * d)) (a * a + d * d)]

theorem hesDisc_factored (a b d : Int) :
    hesDisc a b d = (a - d) * (a - d) + 4 * (b * b) := by
  unfold hesDisc
  rw [<- hes_det4_plus_disc a b d, Int.add_comm (4 * hesDet a b d) _, Int.add_sub_cancel]

theorem hesDisc_nonneg (a b d : Int) : 0 <= hesDisc a b d := by
  rw [hesDisc_factored]
  exact Int.add_nonneg (hes_sq_nonneg (a - d)) (Int.mul_nonneg (by decide : (0 : Int) <= 4) (hes_sq_nonneg b))

theorem hesDet4_le_traceSq (a b d : Int) : 4 * hesDet a b d <= hesTrace a d * hesTrace a d :=
  Int.le_of_sub_nonneg (hesDisc_nonneg a b d)

theorem hesDet_singular_encounter (k : Int) : hesDet k k k = 0 := by
  unfold hesDet
  exact Int.sub_self (k * k)

theorem hesDisc_singular_encounter (k : Int) : hesDisc k (-k) k = 4 * (k * k) := by
  rw [hesDisc_factored, Int.sub_self, Int.zero_mul, Int.zero_add, Int.neg_mul_neg]

theorem hesDet_diag (a d : Int) : hesDet a 0 d = a * d := by
  unfold hesDet
  rw [Int.mul_zero, Int.sub_zero]

theorem hesDisc_diag (a d : Int) : hesDisc a 0 d = (a - d) * (a - d) := by
  rw [hesDisc_factored, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem hesDet_symm (a b d : Int) : hesDet d b a = hesDet a b d := by
  unfold hesDet
  rw [Int.mul_comm d a]

theorem hesTrace_symm (a d : Int) : hesTrace d a = hesTrace a d :=
  Int.add_comm d a

theorem hesDisc_symm_ad (a b d : Int) : hesDisc d b a = hesDisc a b d := by
  unfold hesDisc
  rw [hesTrace_symm, hesDet_symm]

theorem hesDisc_even_b (a b d : Int) : hesDisc a (-b) d = hesDisc a b d := by
  unfold hesDisc hesDet
  rw [Int.neg_mul_neg b b]

theorem hesDet_scale (c a b d : Int) : hesDet (c * a) (c * b) (c * d) = c * c * hesDet a b d := by
  unfold hesDet
  have hc : forall x y : Int, (c * x) * (c * y) = c * c * (x * y) := by
    intro x y
    rw [Int.mul_assoc c x (c * y), Int.mul_comm x (c * y), Int.mul_assoc c y x, Int.mul_comm y x, <- Int.mul_assoc c c (x * y)]
  rw [hc a d, hc b b, <- Int.mul_sub (c * c) (a * d) (b * b)]

theorem hesTrace_scale (c a d : Int) : hesTrace (c * a) (c * d) = c * hesTrace a d :=
  (Int.mul_add c a d).symm

theorem hesDisc_scale (c a b d : Int) :
    hesDisc (c * a) (c * b) (c * d) = c * c * hesDisc a b d := by
  rw [hesDisc_factored, hesDisc_factored, <- Int.mul_sub c a d]
  have hk : forall x : Int, (c * x) * (c * x) = c * c * (x * x) := by
    intro x
    rw [Int.mul_assoc c x (c * x), Int.mul_comm x (c * x), Int.mul_assoc c x x, <- Int.mul_assoc c c (x * x)]
  rw [hk (a - d), hk b]
  rw [<- Int.mul_assoc 4 (c * c) (b * b), Int.mul_comm 4 (c * c), Int.mul_assoc (c * c) 4 (b * b)]
  rw [<- Int.mul_add (c * c) ((a - d) * (a - d)) (4 * (b * b))]

theorem hesDet_pos_of_diag_pos {a d : Int} (ha : 0 < a) (hd : 0 < d) : 0 < hesDet a 0 d := by
  rw [hesDet_diag]
  exact Int.mul_pos ha hd

theorem hesTrace_neg_sub (a b d : Int) : hesDet (-a) b (-d) = hesDet a b d := by
  unfold hesDet
  rw [Int.neg_mul_neg a d]

end LiouvilleHessianGap
