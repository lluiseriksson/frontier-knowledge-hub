/-
  arXiv:2612.10818 — Hexagonal Altermagnet d-Wave Spin-Splitting Norm & Parity Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace HexAltermagnetSplitting

def dWaveX (kx ky : Int) : Int := 2 * kx * ky

def dWaveY (kx ky : Int) : Int := kx * kx - ky * ky

def gWaveZ (kx ky kz : Int) : Int := kz * kx * (kx * kx - 3 * ky * ky)

def inPlaneSq (kx ky : Int) : Int := dWaveX kx ky * dWaveX kx ky + dWaveY kx ky * dWaveY kx ky

theorem alt_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem dWaveX_even (kx ky : Int) : dWaveX (-kx) (-ky) = dWaveX kx ky := by
  unfold dWaveX
  rw [Int.mul_assoc 2 (-kx) (-ky), Int.neg_mul_neg, <- Int.mul_assoc 2 kx ky]

theorem dWaveY_even (kx ky : Int) : dWaveY (-kx) (-ky) = dWaveY kx ky := by
  unfold dWaveY
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem gWaveZ_even (kx ky kz : Int) : gWaveZ (-kx) (-ky) (-kz) = gWaveZ kx ky kz := by
  unfold gWaveZ
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.mul_assoc 3 (-ky) (-ky), Int.neg_mul_neg, <- Int.mul_assoc 3 ky ky]

theorem dWaveX_swap_skew (kx ky : Int) : dWaveX ky kx = dWaveX kx ky := by
  unfold dWaveX
  rw [Int.mul_assoc 2 ky kx, Int.mul_comm ky kx, <- Int.mul_assoc 2 kx ky]

theorem dWaveY_swap_skew (kx ky : Int) : dWaveY ky kx = -dWaveY kx ky := by
  unfold dWaveY
  rw [@Int.sub_eq_add_neg (ky * ky) (kx * kx), @Int.sub_eq_add_neg (kx * kx) (ky * ky)]
  rw [@Int.neg_add (kx * kx) (-(ky * ky)), Int.neg_neg, Int.add_comm (-(kx * kx)) (ky * ky)]

theorem dWaveY_diag_zero (k : Int) : dWaveY k k = 0 := Int.sub_self (k * k)

theorem dWaveX_zero_left (ky : Int) : dWaveX 0 ky = 0 := by
  unfold dWaveX
  rw [Int.mul_zero, Int.zero_mul]

theorem gWaveZ_zero_kz (kx ky : Int) : gWaveZ kx ky 0 = 0 := by
  unfold gWaveZ
  rw [Int.zero_mul, Int.zero_mul]

theorem gWaveZ_zero_kx (ky kz : Int) : gWaveZ 0 ky kz = 0 := by
  unfold gWaveZ
  rw [Int.mul_zero, Int.zero_mul]

theorem inPlaneSq_eq_rad4 (kx ky : Int) :
    inPlaneSq kx ky = (kx * kx + ky * ky) * (kx * kx + ky * ky) := by
  unfold inPlaneSq dWaveX dWaveY
  have hx : (2 * kx * ky) * (2 * kx * ky) = 4 * ((kx * kx) * (ky * ky)) := by
    rw [Int.mul_assoc 2 kx ky]
    have h4 : forall t : Int, (2 * t) * (2 * t) = 4 * (t * t) := by
      intro t
      rw [Int.mul_assoc 2 t (2 * t), Int.mul_comm t (2 * t), Int.mul_assoc 2 t t, <- Int.mul_assoc 2 2 (t * t)]
      rfl
    have hsq : (kx * ky) * (kx * ky) = (kx * kx) * (ky * ky) := by
      rw [Int.mul_assoc kx ky (kx * ky), Int.mul_comm ky (kx * ky), Int.mul_assoc kx ky ky]
      rw [<- Int.mul_assoc kx kx (ky * ky)]
    rw [h4 (kx * ky), hsq]
  have hy : (kx * kx - ky * ky) * (kx * kx - ky * ky) =
      (kx * kx) * (kx * kx) + (ky * ky) * (ky * ky) - 2 * ((kx * kx) * (ky * ky)) := by
    have hsub : forall a b : Int, (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
      intro a b
      rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
      rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
      rw [@Int.sub_eq_add_neg (_ + -_) (_ + -_), @Int.neg_add _ (-(b * b)), Int.neg_neg]
      rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b)]
      rw [<- Int.add_assoc (-(a * b)) (-(a * b)) (b * b), Int.add_comm (-(a * b) + -(a * b)) (b * b)]
      rw [<- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
      rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]
    exact hsub (kx * kx) (ky * ky)
  have hadd : forall a b : Int, (a + b) * (a + b) = (a * a + b * b) + 2 * (a * b) := by
    intro a b
    rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
    rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
    rw [<- Int.two_mul (a * b), Int.add_comm (2 * (a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (2 * (a * b))]
  rw [hx, hy, hadd (kx * kx) (ky * ky)]
  have hcomb : forall X P : Int, 4 * P + (X - 2 * P) = X + 2 * P := by
    intro X P
    rw [@Int.sub_eq_add_neg X (2 * P), Int.add_comm X (-(2 * P)), <- Int.add_assoc (4 * P) (-(2 * P)) X]
    have h42 : 4 * P + -(2 * P) = 2 * P := by
      rw [<- @Int.sub_eq_add_neg (4 * P) (2 * P), <- Int.sub_mul 4 2 P]
      rfl
    rw [h42, Int.add_comm (2 * P) X]
  exact hcomb ((kx * kx) * (kx * kx) + (ky * ky) * (ky * ky)) ((kx * kx) * (ky * ky))

theorem inPlaneSq_nonneg (kx ky : Int) : 0 <= inPlaneSq kx ky := by
  rw [inPlaneSq_eq_rad4]
  exact alt_sq_nonneg (kx * kx + ky * ky)

theorem inPlaneSq_even (kx ky : Int) : inPlaneSq (-kx) (-ky) = inPlaneSq kx ky := by
  unfold inPlaneSq
  rw [dWaveX_even, dWaveY_even]

theorem inPlaneSq_swap (kx ky : Int) : inPlaneSq ky kx = inPlaneSq kx ky := by
  rw [inPlaneSq_eq_rad4, inPlaneSq_eq_rad4, Int.add_comm (ky * ky) (kx * kx)]

theorem inPlaneSq_scale (m kx ky : Int) :
    inPlaneSq (m * kx) (m * ky) = m * m * m * m * inPlaneSq kx ky := by
  rw [inPlaneSq_eq_rad4, inPlaneSq_eq_rad4]
  have hm : (m * kx) * (m * kx) + (m * ky) * (m * ky) = m * m * (kx * kx + ky * ky) := by
    have hf : forall u : Int, (m * u) * (m * u) = m * m * (u * u) := by
      intro u
      rw [Int.mul_assoc m u (m * u), Int.mul_comm u (m * u), Int.mul_assoc m u u, <- Int.mul_assoc m m (u * u)]
    rw [hf kx, hf ky, <- Int.mul_add (m * m) (kx * kx) (ky * ky)]
  rw [hm]
  have hp : forall r u : Int, (r * u) * (r * u) = (r * r) * (u * u) := by
    intro r u
    rw [Int.mul_assoc r u (r * u), Int.mul_comm u (r * u), Int.mul_assoc r u u, <- Int.mul_assoc r r (u * u)]
  rw [hp (m * m) (kx * kx + ky * ky)]
  rw [<- Int.mul_assoc (m * m) m m]

theorem inPlaneSq_zero : inPlaneSq 0 0 = 0 := rfl

theorem dWaveX_scale (m kx ky : Int) : dWaveX (m * kx) (m * ky) = m * m * dWaveX kx ky := by
  unfold dWaveX
  rw [<- Int.mul_assoc 2 m kx, Int.mul_comm 2 m, Int.mul_assoc m 2 kx]
  rw [<- Int.mul_assoc (m * (2 * kx)) m ky, Int.mul_comm (m * (2 * kx)) m]
  rw [<- Int.mul_assoc m m (2 * kx), Int.mul_assoc (m * m) (2 * kx) ky]

theorem dWaveY_scale (m kx ky : Int) : dWaveY (m * kx) (m * ky) = m * m * dWaveY kx ky := by
  unfold dWaveY
  have hf : forall u : Int, (m * u) * (m * u) = m * m * (u * u) := by
    intro u
    rw [Int.mul_assoc m u (m * u), Int.mul_comm u (m * u), Int.mul_assoc m u u, <- Int.mul_assoc m m (u * u)]
  rw [hf kx, hf ky, <- Int.mul_sub (m * m) (kx * kx) (ky * ky)]

theorem gWaveZ_scale (m kx ky kz : Int) :
    gWaveZ (m * kx) (m * ky) (m * kz) = m * m * m * m * gWaveZ kx ky kz := by
  unfold gWaveZ
  have hf : forall u : Int, (m * u) * (m * u) = m * m * (u * u) := by
    intro u
    rw [Int.mul_assoc m u (m * u), Int.mul_comm u (m * u), Int.mul_assoc m u u, <- Int.mul_assoc m m (u * u)]
  have h1 : (m * kz) * (m * kx) = m * m * (kz * kx) := by
    rw [Int.mul_assoc m kz (m * kx), Int.mul_comm kz (m * kx), Int.mul_assoc m kx kz, Int.mul_comm kx kz, <- Int.mul_assoc m m (kz * kx)]
  have h2 : (m * kx) * (m * kx) - 3 * (m * ky) * (m * ky) = m * m * (kx * kx - 3 * ky * ky) := by
    rw [Int.mul_assoc 3 (m * ky) (m * ky), Int.mul_assoc 3 ky ky]
    rw [hf kx, hf ky, <- Int.mul_assoc 3 (m * m) (ky * ky), Int.mul_comm 3 (m * m), Int.mul_assoc (m * m) 3 (ky * ky)]
    rw [<- Int.mul_sub (m * m) (kx * kx) (3 * (ky * ky))]
  rw [h1, h2]
  rw [Int.mul_assoc (m * m) (kz * kx) (m * m * (kx * kx - 3 * ky * ky))]
  rw [Int.mul_comm (kz * kx) (m * m * (kx * kx - 3 * ky * ky))]
  rw [Int.mul_assoc (m * m) (kx * kx - 3 * ky * ky) (kz * kx)]
  rw [<- Int.mul_assoc (m * m) (m * m) ((kx * kx - 3 * ky * ky) * (kz * kx))]
  rw [Int.mul_comm (kx * kx - 3 * ky * ky) (kz * kx)]
  rw [<- Int.mul_assoc (m * m) m m]

theorem inPlaneSq_ge_dWaveY_sq (kx ky : Int) :
    dWaveY kx ky * dWaveY kx ky <= inPlaneSq kx ky := by
  unfold inPlaneSq
  have h := Int.add_le_add_right (alt_sq_nonneg (dWaveX kx ky)) (dWaveY kx ky * dWaveY kx ky)
  rw [Int.zero_add] at h
  exact h

end HexAltermagnetSplitting
