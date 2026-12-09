/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10954
  Kim et al. — Neutron Star TOV Pressure Monotonicity & RMF Effective Mass Bound
  (20 theorems, Init-only).
-/

namespace NeutronStarTovMonotonicity

def tovNum (g eps pres mass fluxR : Int) : Int :=
  g * (eps + pres) * (mass + fluxR * pres)

def tovDen (g mass r : Int) : Int :=
  r * (r - 2 * g * mass)

def rmfMass2 (a mN s : Int) : Int :=
  2 * mN - 2 * s + a * (s * s)

def rmfFloor2 (a mN : Int) : Int :=
  2 * a * mN - 1

theorem ns_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem tovNum_nonneg {g eps pres mass fluxR : Int}
    (hg : 0 <= g) (he : 0 <= eps) (hp : 0 <= pres) (hm : 0 <= mass) (hf : 0 <= fluxR) :
    0 <= tovNum g eps pres mass fluxR := by
  unfold tovNum
  exact Int.mul_nonneg (Int.mul_nonneg hg (Int.add_nonneg he hp))
    (Int.add_nonneg hm (Int.mul_nonneg hf hp))

theorem tovNum_pos {g eps pres mass fluxR : Int}
    (hg : 0 < g) (he : 0 < eps) (hp : 0 <= pres) (hm : 0 < mass) (hf : 0 <= fluxR) :
    0 < tovNum g eps pres mass fluxR := by
  unfold tovNum
  exact Int.mul_pos (Int.mul_pos hg (Int.add_pos_of_pos_of_nonneg he hp))
    (Int.add_pos_of_pos_of_nonneg hm (Int.mul_nonneg hf hp))

theorem tovNum_surface (g eps mass fluxR : Int) :
    tovNum g eps 0 mass fluxR = g * eps * mass := by
  unfold tovNum
  rw [Int.add_zero, Int.mul_zero, Int.add_zero]

theorem tovNum_zero_g (eps pres mass fluxR : Int) : tovNum 0 eps pres mass fluxR = 0 := by
  unfold tovNum
  rw [Int.zero_mul, Int.zero_mul]

theorem tovNum_mono_pres {g eps p1 p2 mass fluxR : Int}
    (hg : 0 <= g) (he : 0 <= eps) (hm : 0 <= mass) (hf : 0 <= fluxR)
    (hp1 : 0 <= p1) (hp : p1 <= p2) :
    tovNum g eps p1 mass fluxR <= tovNum g eps p2 mass fluxR := by
  unfold tovNum
  have h1 := Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left hp eps) hg
  have h2 := Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hp hf) mass
  have hn1 := Int.add_nonneg hm (Int.mul_nonneg hf hp1)
  have hn2 := Int.mul_nonneg hg (Int.add_nonneg he (Int.le_trans hp1 hp))
  exact Int.mul_le_mul h1 h2 hn1 hn2

theorem tovDen_pos {g mass r : Int} (hr : 0 < r) (hs : 2 * g * mass < r) :
    0 < tovDen g mass r :=
  Int.mul_pos hr (Int.sub_pos.mpr hs)

theorem tovDen_le_rSq {g mass r : Int} (hr : 0 <= r) (hg : 0 <= g) (hm : 0 <= mass) :
    tovDen g mass r <= r * r := by
  unfold tovDen
  have h2gm : 0 <= 2 * g * mass := Int.mul_nonneg (Int.mul_nonneg (by decide) hg) hm
  exact Int.mul_le_mul_of_nonneg_left (Int.sub_le_self r h2gm) hr

theorem tovDen_newtonian (mass r : Int) : tovDen 0 mass r = r * r := by
  unfold tovDen
  rw [Int.mul_zero, Int.zero_mul, Int.sub_zero]

theorem tov_grad_nonpos {g eps pres mass fluxR : Int}
    (hg : 0 <= g) (he : 0 <= eps) (hp : 0 <= pres) (hm : 0 <= mass) (hf : 0 <= fluxR) :
    -tovNum g eps pres mass fluxR <= 0 :=
  Int.neg_nonpos_of_nonneg (tovNum_nonneg hg he hp hm hf)

theorem rmf_complete_sq (a mN s : Int) :
    a * rmfMass2 a mN s - rmfFloor2 a mN = (a * s - 1) * (a * s - 1) := by
  unfold rmfMass2 rmfFloor2
  rw [Int.mul_add a (2 * mN - 2 * s) (a * (s * s)), Int.mul_sub a (2 * mN) (2 * s)]
  have hs : (a * s - 1) * (a * s - 1) = (a * s) * (a * s) + 1 - 2 * (a * s) := by
    rw [Int.sub_mul (a * s) 1 (a * s - 1), Int.mul_sub (a * s) (a * s) 1, Int.mul_sub 1 (a * s) 1]
    rw [Int.mul_one (a * s), Int.one_mul (a * s), Int.mul_one 1]
    rw [@Int.sub_eq_add_neg ((a * s) * (a * s)) (a * s), @Int.sub_eq_add_neg (a * s) 1]
    rw [@Int.sub_eq_add_neg ((a * s) * (a * s) + -(a * s)) (a * s + -1), @Int.neg_add (a * s) (-1), Int.neg_neg]
    rw [Int.add_assoc ((a * s) * (a * s)) (-(a * s)) (-(a * s) + 1)]
    rw [<- Int.add_assoc (-(a * s)) (-(a * s)) 1, Int.add_comm (-(a * s) + -(a * s)) 1]
    rw [<- Int.add_assoc ((a * s) * (a * s)) 1 (-(a * s) + -(a * s))]
    rw [<- @Int.neg_add (a * s) (a * s), <- Int.two_mul (a * s)]
    rw [<- @Int.sub_eq_add_neg ((a * s) * (a * s) + 1) (2 * (a * s))]
  rw [hs]
  have hf : (a * s) * (a * s) = a * (a * (s * s)) := by
    rw [Int.mul_assoc a s (a * s), Int.mul_comm s (a * s), Int.mul_assoc a s s]
  have h2a : a * (2 * mN) = 2 * a * mN := by
    rw [<- Int.mul_assoc a 2 mN, Int.mul_comm a 2, Int.mul_assoc 2 a mN]
  have h2s : a * (2 * s) = 2 * (a * s) := by
    rw [<- Int.mul_assoc a 2 s, Int.mul_comm a 2, Int.mul_assoc 2 a s]
  rw [hf, h2a, h2s]
  rw [@Int.sub_eq_add_neg (2 * a * mN) (2 * (a * s))]
  rw [@Int.sub_eq_add_neg (2 * a * mN) 1]
  rw [@Int.sub_eq_add_neg ((2 * a * mN + -(2 * (a * s))) + a * (a * (s * s))) (2 * a * mN + -1)]
  rw [@Int.neg_add (2 * a * mN) (-1), Int.neg_neg]
  rw [Int.add_comm (2 * a * mN + -(2 * (a * s))) (a * (a * (s * s)))]
  rw [Int.add_assoc (a * (a * (s * s))) (2 * a * mN + -(2 * (a * s))) (-(2 * a * mN) + 1)]
  rw [Int.add_assoc (2 * a * mN) (-(2 * (a * s))) (-(2 * a * mN) + 1)]
  rw [Int.add_comm (-(2 * (a * s))) (-(2 * a * mN) + 1), Int.add_assoc (-(2 * a * mN)) 1 (-(2 * (a * s)))]
  rw [<- Int.add_assoc (2 * a * mN) (-(2 * a * mN)) (1 + -(2 * (a * s))), Int.add_right_neg, Int.zero_add]
  rw [<- Int.add_assoc (a * (a * (s * s))) 1 (-(2 * (a * s))), <- @Int.sub_eq_add_neg (a * (a * (s * s)) + 1) (2 * (a * s))]

theorem rmf_mass_ge_floor {a mN s : Int} : rmfFloor2 a mN <= a * rmfMass2 a mN s := by
  apply Int.le_of_sub_nonneg
  rw [rmf_complete_sq]
  exact ns_sq_nonneg (a * s - 1)

theorem rmf_floor_attained (mN : Int) : rmfFloor2 1 mN = 1 * rmfMass2 1 mN 1 := by
  have h := rmf_complete_sq 1 mN 1
  have h0 : (1 * (1 : Int) - 1) * (1 * 1 - 1) = 0 := rfl
  rw [h0] at h
  have h1 := Int.sub_add_cancel (1 * rmfMass2 1 mN 1) (rmfFloor2 1 mN)
  rw [h, Int.zero_add] at h1
  exact h1

theorem rmfMass2_zero_sig (a mN : Int) : rmfMass2 a mN 0 = 2 * mN := by
  unfold rmfMass2
  rw [Int.mul_zero, Int.sub_zero, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem rmfMass2_mono_mN {a x1 x2 s : Int} (h : x1 <= x2) :
    rmfMass2 a x1 s <= rmfMass2 a x2 s := by
  unfold rmfMass2
  exact Int.add_le_add_right (Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left h (by decide)) (2 * s)) (a * (s * s))

theorem rmfMass2_mono_a {a1 a2 mN s : Int} (h : a1 <= a2) :
    rmfMass2 a1 mN s <= rmfMass2 a2 mN s := by
  unfold rmfMass2
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right h (ns_sq_nonneg s)) (2 * mN - 2 * s)

theorem rmfMass2_even_s_flip (a mN s : Int) :
    rmfMass2 a mN s - rmfMass2 a mN (-s) = -(4 * s) := by
  unfold rmfMass2
  rw [Int.neg_mul_neg s s, Int.mul_neg 2 s]
  rw [@Int.sub_eq_add_neg (2 * mN) (-(2 * s)), Int.neg_neg]
  rw [@Int.sub_eq_add_neg (2 * mN - 2 * s + a * (s * s)) (2 * mN + 2 * s + a * (s * s))]
  rw [@Int.neg_add (2 * mN + 2 * s) (a * (s * s)), @Int.neg_add (2 * mN) (2 * s)]
  rw [Int.add_assoc (2 * mN - 2 * s) (a * (s * s)) ((-(2 * mN) + -(2 * s)) + -(a * (s * s)))]
  rw [Int.add_comm (-(2 * mN) + -(2 * s)) (-(a * (s * s)))]
  rw [<- Int.add_assoc (a * (s * s)) (-(a * (s * s))) (-(2 * mN) + -(2 * s)), Int.add_right_neg, Int.zero_add]
  rw [@Int.sub_eq_add_neg (2 * mN) (2 * s), Int.add_assoc (2 * mN) (-(2 * s)) (-(2 * mN) + -(2 * s))]
  rw [Int.add_comm (-(2 * s)) (-(2 * mN) + -(2 * s)), Int.add_assoc (-(2 * mN)) (-(2 * s)) (-(2 * s))]
  rw [<- Int.add_assoc (2 * mN) (-(2 * mN)) (-(2 * s) + -(2 * s)), Int.add_right_neg, Int.zero_add]
  rw [<- @Int.neg_add (2 * s) (2 * s)]
  have h4 : 2 * s + 2 * s = 4 * s := by
    have h2 : (4 : Int) = 2 + 2 := rfl
    rw [h2, Int.add_mul 2 2 s]
  rw [h4]

theorem rmfFloor2_mono_a {a1 a2 mN : Int} (hm : 0 <= mN) (ha : a1 <= a2) :
    rmfFloor2 a1 mN <= rmfFloor2 a2 mN := by
  unfold rmfFloor2
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left ha (by decide)) hm) 1

theorem tovDen_scale_r (k g mass r : Int) :
    tovDen (k * g) mass (k * r) = k * k * tovDen g mass r := by
  unfold tovDen
  have hm : 2 * (k * g) * mass = k * (2 * g * mass) := by
    rw [<- Int.mul_assoc 2 k g, Int.mul_comm 2 k, Int.mul_assoc k 2 g, Int.mul_assoc k (2 * g) mass]
  rw [hm, <- Int.mul_sub k r (2 * g * mass)]
  rw [Int.mul_assoc k r (k * (r - 2 * g * mass)), Int.mul_comm r (k * (r - 2 * g * mass))]
  rw [Int.mul_assoc k (r - 2 * g * mass) r, Int.mul_comm (r - 2 * g * mass) r, <- Int.mul_assoc k k (r * (r - 2 * g * mass))]

theorem tovNum_nonpos_neg_g {g eps pres mass fluxR : Int}
    (hg : 0 <= g) (he : 0 <= eps) (hp : 0 <= pres) (hm : 0 <= mass) (hf : 0 <= fluxR) :
    tovNum (-g) eps pres mass fluxR <= 0 := by
  unfold tovNum
  rw [Int.neg_mul g (eps + pres), Int.neg_mul (g * (eps + pres)) (mass + fluxR * pres)]
  exact tov_grad_nonpos hg he hp hm hf

end NeutronStarTovMonotonicity
