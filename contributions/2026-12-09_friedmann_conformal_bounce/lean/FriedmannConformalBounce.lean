/-
  arXiv:2612.10900 — Early-Universe Conformal Friedmann Constraint & Bounce Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace FriedmannConformalBounce

def friedRHS (cRho a kappa : Int) : Int := cRho * (a * a) * (a * a) - kappa * (a * a)

def admKernel (cP piSq cRho a kappa : Int) : Int := cP * piSq - friedRHS cRho a kappa

def admHam (pref cP piSq cRho a kappa : Int) : Int := pref * admKernel cP piSq cRho a kappa

theorem fr_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem friedRHS_factor (cRho a kappa : Int) :
    friedRHS cRho a kappa = (a * a) * (cRho * (a * a) - kappa) := by
  unfold friedRHS
  rw [Int.mul_sub (a * a) (cRho * (a * a)) kappa, Int.mul_comm (a * a) (cRho * (a * a)), Int.mul_comm (a * a) kappa]

theorem friedRHS_nonneg_of_cond {cRho a kappa : Int} (hc : kappa <= cRho * (a * a)) :
    0 <= friedRHS cRho a kappa := by
  rw [friedRHS_factor]
  exact Int.mul_nonneg (fr_sq_nonneg a) (Int.sub_nonneg_of_le hc)

theorem friedRHS_open_nonneg {cRho : Int} (hc : 0 <= cRho) (a : Int) :
    0 <= friedRHS cRho a (-1) := by
  rw [friedRHS_factor]
  have hn : -1 <= cRho * (a * a) := Int.le_trans (by decide : (-1 : Int) <= 0) (Int.mul_nonneg hc (fr_sq_nonneg a))
  exact Int.mul_nonneg (fr_sq_nonneg a) (Int.sub_nonneg_of_le hn)

theorem friedRHS_flat (cRho a : Int) : friedRHS cRho a 0 = cRho * (a * a) * (a * a) := by
  unfold friedRHS
  rw [Int.zero_mul, Int.sub_zero]

theorem friedRHS_flat_nonneg {cRho : Int} (hc : 0 <= cRho) (a : Int) :
    0 <= friedRHS cRho a 0 := by
  rw [friedRHS_flat]
  exact Int.mul_nonneg (Int.mul_nonneg hc (fr_sq_nonneg a)) (fr_sq_nonneg a)

theorem friedRHS_zero_a (cRho kappa : Int) : friedRHS cRho 0 kappa = 0 := by
  unfold friedRHS
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.sub_zero]

theorem friedRHS_even_a (cRho a kappa : Int) :
    friedRHS cRho (-a) kappa = friedRHS cRho a kappa := by
  unfold friedRHS
  rw [Int.neg_mul_neg]

theorem friedRHS_anti_kappa {cRho a k1 k2 : Int} (hk : k1 <= k2) :
    friedRHS cRho a k2 <= friedRHS cRho a k1 := by
  unfold friedRHS
  rw [@Int.sub_eq_add_neg (cRho * (a * a) * (a * a)) (k2 * (a * a))]
  rw [@Int.sub_eq_add_neg (cRho * (a * a) * (a * a)) (k1 * (a * a))]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_right hk (fr_sq_nonneg a))) (cRho * (a * a) * (a * a))

theorem friedRHS_mono_cRho {c1 c2 a kappa : Int} (hc : c1 <= c2) :
    friedRHS c1 a kappa <= friedRHS c2 a kappa := by
  unfold friedRHS
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hc (fr_sq_nonneg a)) (fr_sq_nonneg a)) (kappa * (a * a))

theorem friedRHS_bounce_vanish (cRho a : Int) :
    friedRHS cRho a (cRho * (a * a)) = 0 := by
  rw [friedRHS_factor, Int.sub_self, Int.mul_zero]

theorem admKernel_vanish {cP piSq cRho a kappa : Int} (h : cP * piSq = friedRHS cRho a kappa) :
    admKernel cP piSq cRho a kappa = 0 := by
  unfold admKernel
  rw [h, Int.sub_self]

theorem admKernel_nonneg_sub {cP piSq cRho a kappa : Int} (h : friedRHS cRho a kappa <= cP * piSq) :
    0 <= admKernel cP piSq cRho a kappa :=
  Int.sub_nonneg_of_le h

theorem admKernel_mono_piSq {cP p1 p2 cRho a kappa : Int} (hc : 0 <= cP) (hp : p1 <= p2) :
    admKernel cP p1 cRho a kappa <= admKernel cP p2 cRho a kappa := by
  unfold admKernel
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hp hc) (friedRHS cRho a kappa)

theorem admKernel_zero_pi (cP cRho a kappa : Int) :
    admKernel cP 0 cRho a kappa = -friedRHS cRho a kappa := by
  unfold admKernel
  rw [Int.mul_zero, Int.zero_sub]

theorem admHam_vanish {pref cP piSq cRho a kappa : Int} (h : cP * piSq = friedRHS cRho a kappa) :
    admHam pref cP piSq cRho a kappa = 0 := by
  unfold admHam
  rw [admKernel_vanish h, Int.mul_zero]

theorem admHam_zero_pref (cP piSq cRho a kappa : Int) :
    admHam 0 cP piSq cRho a kappa = 0 := by
  unfold admHam
  rw [Int.zero_mul]

theorem admHam_even_a (pref cP piSq cRho a kappa : Int) :
    admHam pref cP piSq cRho (-a) kappa = admHam pref cP piSq cRho a kappa := by
  unfold admHam admKernel
  rw [friedRHS_even_a]

theorem admHam_neg_pref_nonneg {pref cP piSq cRho a kappa : Int}
    (hp : pref <= 0) (hk : admKernel cP piSq cRho a kappa <= 0) :
    0 <= admHam pref cP piSq cRho a kappa :=
  Int.mul_nonneg_of_nonpos_of_nonpos hp hk

theorem admHam_neg_pref_nonpos {pref cP piSq cRho a kappa : Int}
    (hp : pref <= 0) (hk : 0 <= admKernel cP piSq cRho a kappa) :
    admHam pref cP piSq cRho a kappa <= 0 :=
  Int.mul_nonpos_of_nonpos_of_nonneg hp hk

end FriedmannConformalBounce
