/-
  arXiv:2612.10762 — Nonlocal Coulomb Interaction Decomposition & Plasmon Mode Shift Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PlasmonCoulombModeShift

def locForm (u1 u2 r1 r2 : Int) : Int := u1 * (r1 * r1) + u2 * (r2 * r2)
def totalForm (g u1 u2 vnl r1 r2 : Int) : Int := g * locForm u1 u2 r1 r2 + vnl
def dielecRes (s v chi : Int) : Int := s - v * chi
def kernelForm (chiInv v : Int) : Int := chiInv - v

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

private theorem sq_pos_of_ne_zero {x : Int} (hx : x ≠ 0) : 0 < x * x := by
  rcases Int.lt_trichotomy x 0 with hlt | heq | hgt
  · have hn : 0 < -x := Int.neg_pos.mpr hlt
    have hm : 0 < (-x) * (-x) := Int.mul_pos hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm
  · exact absurd heq hx
  · exact Int.mul_pos hgt hgt

theorem loc_form_nonneg {u1 u2 : Int} (h1 : 0 <= u1) (h2 : 0 <= u2) (r1 r2 : Int) :
    0 <= locForm u1 u2 r1 r2 := by
  unfold locForm
  exact Int.add_nonneg (Int.mul_nonneg h1 (sq_nonneg_int r1)) (Int.mul_nonneg h2 (sq_nonneg_int r2))

theorem loc_form_pos_left {u1 u2 r1 : Int} (h1 : 0 < u1) (h2 : 0 <= u2) (hr1 : r1 ≠ 0) (r2 : Int) :
    0 < locForm u1 u2 r1 r2 := by
  unfold locForm
  exact Int.add_pos_of_pos_of_nonneg (Int.mul_pos h1 (sq_pos_of_ne_zero hr1)) (Int.mul_nonneg h2 (sq_nonneg_int r2))

theorem loc_form_pos_right {u1 u2 : Int} (h1 : 0 <= u1) (h2 : 0 < u2) (r1 : Int) {r2 : Int} (hr2 : r2 ≠ 0) :
    0 < locForm u1 u2 r1 r2 := by
  unfold locForm
  exact Int.add_pos_of_nonneg_of_pos (Int.mul_nonneg h1 (sq_nonneg_int r1)) (Int.mul_pos h2 (sq_pos_of_ne_zero hr2))

theorem loc_form_zero_vec (u1 u2 : Int) : locForm u1 u2 0 0 = 0 := by
  unfold locForm
  rw [Int.mul_zero 0, Int.mul_zero u1, Int.mul_zero u2, Int.add_zero]

theorem loc_form_zero_coupling (r1 r2 : Int) : locForm 0 0 r1 r2 = 0 := by
  unfold locForm
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem loc_form_monotone_u {u1a u1b u2a u2b : Int} (h1 : u1a <= u1b) (h2 : u2a <= u2b) (r1 r2 : Int) :
    locForm u1a u2a r1 r2 <= locForm u1b u2b r1 r2 := by
  unfold locForm
  exact Int.add_le_add
    (Int.mul_le_mul_of_nonneg_right h1 (sq_nonneg_int r1))
    (Int.mul_le_mul_of_nonneg_right h2 (sq_nonneg_int r2))

theorem loc_form_even_parity (u1 u2 r1 r2 : Int) :
    locForm u1 u2 (-r1) (-r2) = locForm u1 u2 r1 r2 := by
  unfold locForm
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem loc_form_scale (k u1 u2 r1 r2 : Int) :
    locForm u1 u2 (k * r1) (k * r2) = (k * k) * locForm u1 u2 r1 r2 := by
  unfold locForm
  have hsq : ∀ r : Int, (k * r) * (k * r) = (k * k) * (r * r) := by
    intro r
    rw [Int.mul_assoc k r (k * r), Int.mul_comm r (k * r), Int.mul_assoc k r r, ← Int.mul_assoc k k (r * r)]
  have hterm : ∀ u r : Int, u * ((k * k) * (r * r)) = (k * k) * (u * (r * r)) := by
    intro u r
    rw [← Int.mul_assoc u (k * k) (r * r), Int.mul_comm u (k * k), Int.mul_assoc (k * k) u (r * r)]
  rw [hsq r1, hsq r2, hterm u1 r1, hterm u2 r2, Int.mul_add]

theorem total_form_diff (g1 g2 u1 u2 vnl r1 r2 : Int) :
    totalForm g2 u1 u2 vnl r1 r2 - totalForm g1 u1 u2 vnl r1 r2 =
      (g2 - g1) * locForm u1 u2 r1 r2 := by
  unfold totalForm
  have hs1 :
      g2 * locForm u1 u2 r1 r2 + vnl - (g1 * locForm u1 u2 r1 r2 + vnl) =
      g2 * locForm u1 u2 r1 r2 - g1 * locForm u1 u2 r1 r2 := by
    rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_comm (-(g1 * locForm u1 u2 r1 r2)) (-vnl)]
    rw [Int.add_assoc (g2 * locForm u1 u2 r1 r2) vnl (-vnl + -(g1 * locForm u1 u2 r1 r2))]
    rw [← Int.add_assoc vnl (-vnl) (-(g1 * locForm u1 u2 r1 r2)), Int.add_right_neg, Int.zero_add]
    exact (Int.sub_eq_add_neg).symm
  rw [hs1, Int.sub_mul]

theorem total_form_monotone_g {g1 g2 u1 u2 vnl r1 r2 : Int}
    (hg : g1 <= g2) (h1 : 0 <= u1) (h2 : 0 <= u2) :
    totalForm g1 u1 u2 vnl r1 r2 <= totalForm g2 u1 u2 vnl r1 r2 := by
  have hd : 0 <= totalForm g2 u1 u2 vnl r1 r2 - totalForm g1 u1 u2 vnl r1 r2 := by
    rw [total_form_diff]
    exact Int.mul_nonneg (Int.sub_nonneg.mpr hg) (loc_form_nonneg h1 h2 r1 r2)
  exact Int.sub_nonneg.mp hd

theorem total_form_strict_shift {g1 g2 u1 u2 vnl r1 r2 : Int}
    (hg : g1 < g2) (h1 : 0 < u1) (h2 : 0 <= u2) (hr1 : r1 ≠ 0) :
    totalForm g1 u1 u2 vnl r1 r2 < totalForm g2 u1 u2 vnl r1 r2 := by
  have hd : 0 < totalForm g2 u1 u2 vnl r1 r2 - totalForm g1 u1 u2 vnl r1 r2 := by
    rw [total_form_diff]
    exact Int.mul_pos (Int.sub_pos.mpr hg) (loc_form_pos_left h1 h2 hr1 r2)
  exact Int.sub_pos.mp hd

theorem total_form_zero_g (u1 u2 vnl r1 r2 : Int) :
    totalForm 0 u1 u2 vnl r1 r2 = vnl := by
  unfold totalForm
  rw [Int.zero_mul, Int.zero_add]

theorem total_form_ge_nonlocal {g u1 u2 vnl r1 r2 : Int} (hg : 0 <= g) (h1 : 0 <= u1) (h2 : 0 <= u2) :
    vnl <= totalForm g u1 u2 vnl r1 r2 := by
  unfold totalForm
  exact Int.le_add_of_nonneg_left (Int.mul_nonneg hg (loc_form_nonneg h1 h2 r1 r2))

theorem dielec_res_antitone_v {s v1 v2 chi : Int} (hv : v1 <= v2) (hchi : 0 <= chi) :
    dielecRes s v2 chi <= dielecRes s v1 chi := by
  unfold dielecRes
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right hv hchi) s

theorem dielec_res_zero_coupling (s chi : Int) : dielecRes s 0 chi = s := by
  unfold dielecRes
  rw [Int.zero_mul, Int.sub_zero]

theorem dielec_res_zero_chi (s v : Int) : dielecRes s v 0 = s := by
  unfold dielecRes
  rw [Int.mul_zero, Int.sub_zero]

theorem dielec_res_critical (v chi : Int) : dielecRes (v * chi) v chi = 0 := by
  unfold dielecRes
  exact Int.sub_self (v * chi)

theorem dielec_res_pos_of_subcrit {s v chi : Int} (h : v * chi < s) : 0 < dielecRes s v chi :=
  Int.sub_pos.mpr h

theorem kernel_mul_chi_eq_dielec (v chi : Int) :
    kernelForm 1 v * chi = dielecRes chi v chi := by
  unfold kernelForm dielecRes
  rw [Int.sub_mul, Int.one_mul]

theorem kernel_antitone_v {chiInv v1 v2 : Int} (hv : v1 <= v2) :
    kernelForm chiInv v2 <= kernelForm chiInv v1 :=
  Int.sub_le_sub_left hv chiInv

end PlasmonCoulombModeShift
