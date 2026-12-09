/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11036
  Bothmann & Meinzinger — LHC Weizsacker-Williams Flux x*(1-x) <= 1/4 Envelope
  (20 theorems, Init-only).
-/

namespace PhotonuclearWwFluxBounds

def wwFlux (u x : Int) : Int := x * (u - x)

def wwMaxGap (u x : Int) : Int := u * u - 4 * wwFlux u x

theorem ww_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem wwFlux_symm (u x : Int) : wwFlux u (u - x) = wwFlux u x := by
  unfold wwFlux
  have h : u - (u - x) = x := by
    rw [@Int.sub_eq_add_neg u (u - x), @Int.sub_eq_add_neg u x, @Int.neg_add u (-x), Int.neg_neg]
    rw [<- Int.add_assoc u (-u) x, Int.add_right_neg, Int.zero_add]
  rw [h, Int.mul_comm (u - x) x]

theorem wwFlux_zero (u : Int) : wwFlux u 0 = 0 := by
  unfold wwFlux
  exact Int.zero_mul (u - 0)

theorem wwFlux_full (u : Int) : wwFlux u u = 0 := by
  unfold wwFlux
  rw [Int.sub_self, Int.mul_zero]

theorem wwFlux_half (h : Int) : wwFlux (2 * h) h = h * h := by
  unfold wwFlux
  rw [Int.two_mul h, Int.add_sub_cancel]

theorem wwFlux_nonneg {u x : Int} (hx : 0 <= x) (hu : x <= u) : 0 <= wwFlux u x :=
  Int.mul_nonneg hx (Int.sub_nonneg_of_le hu)

theorem wwFlux_pos {u x : Int} (hx : 0 < x) (hu : x < u) : 0 < wwFlux u x :=
  Int.mul_pos hx (Int.sub_pos_of_lt hu)

theorem ww_sqSub_expand (a b : Int) : (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
  rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem wwMaxGap_factored (u x : Int) : wwMaxGap u x = (u - 2 * x) * (u - 2 * x) := by
  unfold wwMaxGap wwFlux
  rw [Int.mul_sub x u x, Int.mul_sub 4 (x * u) (x * x), Int.mul_comm x u]
  rw [ww_sqSub_expand u (2 * x)]
  have h1 : (2 * x) * (2 * x) = 4 * (x * x) := by
    rw [Int.mul_assoc 2 x (2 * x), Int.mul_comm x (2 * x), Int.mul_assoc 2 x x, <- Int.mul_assoc 2 2 (x * x)]
    rfl
  have h2 : 2 * (u * (2 * x)) = 4 * (u * x) := by
    rw [<- Int.mul_assoc u 2 x, Int.mul_comm u 2, Int.mul_assoc 2 u x, <- Int.mul_assoc 2 2 (u * x)]
    rfl
  rw [h1, h2]
  rw [@Int.sub_eq_add_neg (4 * (u * x)) (4 * (x * x)), @Int.sub_eq_add_neg (u * u) (4 * (u * x) + -(4 * (x * x)))]
  rw [@Int.neg_add (4 * (u * x)) (-(4 * (x * x))), Int.neg_neg]
  rw [Int.add_comm (-(4 * (u * x))) (4 * (x * x)), <- Int.add_assoc (u * u) (4 * (x * x)) (-(4 * (u * x)))]
  rw [<- @Int.sub_eq_add_neg (u * u + 4 * (x * x)) (4 * (u * x))]

theorem wwMaxGap_nonneg (u x : Int) : 0 <= wwMaxGap u x := by
  rw [wwMaxGap_factored]
  exact ww_sq_nonneg (u - 2 * x)

theorem wwFlux4_le_u_sq (u x : Int) : 4 * wwFlux u x <= u * u :=
  Int.le_of_sub_nonneg (wwMaxGap_nonneg u x)

theorem wwMaxGap_at_half (h : Int) : wwMaxGap (2 * h) h = 0 := by
  rw [wwMaxGap_factored, Int.sub_self, Int.mul_zero]

theorem wwFlux_scale (k u x : Int) : wwFlux (k * u) (k * x) = k * k * wwFlux u x := by
  unfold wwFlux
  rw [<- Int.mul_sub k u x]
  rw [Int.mul_assoc k x (k * (u - x)), Int.mul_comm x (k * (u - x))]
  rw [Int.mul_assoc k (u - x) x, Int.mul_comm (u - x) x, <- Int.mul_assoc k k (x * (u - x))]

theorem wwMaxGap_scale (k u x : Int) : wwMaxGap (k * u) (k * x) = k * k * wwMaxGap u x := by
  rw [wwMaxGap_factored, wwMaxGap_factored]
  have h1 : k * u - 2 * (k * x) = k * (u - 2 * x) := by
    rw [<- Int.mul_assoc 2 k x, Int.mul_comm 2 k, Int.mul_assoc k 2 x, <- Int.mul_sub k u (2 * x)]
  rw [h1, Int.mul_assoc k (u - 2 * x) (k * (u - 2 * x)), Int.mul_comm (u - 2 * x) (k * (u - 2 * x))]
  rw [Int.mul_assoc k (u - 2 * x) (u - 2 * x), <- Int.mul_assoc k k ((u - 2 * x) * (u - 2 * x))]

theorem wwMaxGap_symm (u x : Int) : wwMaxGap u (u - x) = wwMaxGap u x := by
  unfold wwMaxGap
  rw [wwFlux_symm]

theorem wwFlux_diff (u x1 x2 : Int) :
    wwFlux u x2 - wwFlux u x1 = (x2 - x1) * (u - (x1 + x2)) := by
  unfold wwFlux
  rw [Int.mul_sub x2 u x2, Int.mul_sub x1 u x1]
  rw [Int.sub_mul x2 x1 (u - (x1 + x2)), Int.mul_sub x2 u (x1 + x2), Int.mul_sub x1 u (x1 + x2)]
  rw [Int.mul_add x2 x1 x2, Int.mul_add x1 x1 x2, Int.mul_comm x2 x1]
  have h2 : (x2 * u - (x1 * x2 + x2 * x2)) - (x1 * u - (x1 * x1 + x1 * x2)) =
      (x2 * u - x2 * x2) - (x1 * u - x1 * x1) := by
    rw [@Int.sub_eq_add_neg (x2 * u) (x1 * x2 + x2 * x2), @Int.neg_add (x1 * x2) (x2 * x2)]
    rw [@Int.sub_eq_add_neg (x1 * u) (x1 * x1 + x1 * x2), @Int.neg_add (x1 * x1) (x1 * x2)]
    rw [Int.add_comm (-(x1 * x2)) (-(x2 * x2)), <- Int.add_assoc (x2 * u) (-(x2 * x2)) (-(x1 * x2))]
    rw [<- Int.add_assoc (x1 * u) (-(x1 * x1)) (-(x1 * x2))]
    rw [<- @Int.sub_eq_add_neg (x2 * u) (x2 * x2), <- @Int.sub_eq_add_neg (x1 * u) (x1 * x1)]
    rw [@Int.sub_eq_add_neg ((x2 * u - x2 * x2) + -(x1 * x2)) ((x1 * u - x1 * x1) + -(x1 * x2))]
    rw [@Int.neg_add (x1 * u - x1 * x1) (-(x1 * x2)), Int.neg_neg]
    rw [Int.add_comm (-(x1 * u - x1 * x1)) (x1 * x2)]
    rw [<- Int.add_assoc ((x2 * u - x2 * x2) + -(x1 * x2)) (x1 * x2) (-(x1 * u - x1 * x1))]
    rw [Int.add_assoc (x2 * u - x2 * x2) (-(x1 * x2)) (x1 * x2), Int.add_left_neg, Int.add_zero]
    rw [<- @Int.sub_eq_add_neg (x2 * u - x2 * x2) (x1 * u - x1 * x1)]
  exact h2.symm

theorem wwFlux_mono_half {u x1 x2 : Int} (hx : x1 <= x2) (hu : x1 + x2 <= u) :
    wwFlux u x1 <= wwFlux u x2 := by
  apply Int.le_of_sub_nonneg
  rw [wwFlux_diff]
  exact Int.mul_nonneg (Int.sub_nonneg_of_le hx) (Int.sub_nonneg_of_le hu)

theorem wwFlux_le_u_half {u x : Int} (hx : 0 <= x) (_hu : x <= u) : wwFlux u x <= u * x := by
  unfold wwFlux
  have h1 := Int.sub_le_sub_left hx u
  rw [Int.sub_zero] at h1
  rw [Int.mul_comm u x]
  exact Int.mul_le_mul_of_nonneg_left h1 hx

theorem wwFlux_neg_u (u x : Int) : wwFlux (-u) (-x) = wwFlux u x := by
  unfold wwFlux
  have h : -u - -x = -(u - x) := by
    rw [@Int.sub_eq_add_neg (-u) (-x), Int.neg_neg, @Int.sub_eq_add_neg u x, @Int.neg_add u (-x), Int.neg_neg]
  rw [h, Int.neg_mul_neg]

theorem wwFlux_plus_gap (u x : Int) : 4 * wwFlux u x + wwMaxGap u x = u * u := by
  unfold wwMaxGap
  rw [Int.add_comm (4 * wwFlux u x) _, Int.sub_add_cancel]

end PhotonuclearWwFluxBounds
