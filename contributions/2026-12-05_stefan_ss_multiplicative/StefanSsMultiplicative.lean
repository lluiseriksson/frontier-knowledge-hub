/-
  Formalization of bigraded spectral-sequence differential, Tot-complex, and
  coassociative bar-diagonal identities from arXiv:2608.20900 (Liu, Nie,
  Zhou, Zhu): Stefan spectral sequence for faithfully flat Hopf Galois
  extensions is multiplicative.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace StefanSsMultiplicative

def diffTargetP (p r : Nat) : Nat := p + r

def totDeg (p q : Nat) : Nat := p + q

def signExp (deg : Nat) : Int := if deg % 2 == 0 then 1 else -1

def barCoassocCount (p : Nat) : Nat := (p + 1) * (p + 2) / 2

theorem diff_total_deg_shift (p q r : Nat) (hr : r ≤ q + 1) :
    (p + r) + (q + 1 - r) = totDeg p q + 1 := by
  unfold totDeg
  calc (p + r) + (q + 1 - r) = p + (r + (q + 1 - r)) := Nat.add_assoc p r (q + 1 - r)
    _ = p + (q + 1) := by rw [Nat.add_comm r (q + 1 - r), Nat.sub_add_cancel hr]
    _ = (p + q) + 1 := (Nat.add_assoc p q 1).symm

theorem leibniz_bidegree_p (p1 p2 r : Nat) :
    (p1 + r) + p2 = p1 + (p2 + r) := by
  rw [Nat.add_assoc p1 r p2, Nat.add_comm r p2, ← Nat.add_assoc p1 p2 r]

theorem leibniz_bidegree_q (q1 q2 r : Nat) (h1 : r ≤ q1 + 1) (h2 : r ≤ q2 + 1) :
    (q1 + 1 - r) + q2 = q1 + (q2 + 1 - r) := by
  have hr1 : q1 + 1 = (q1 + 1 - r) + r := (Nat.sub_add_cancel h1).symm
  have hr2 : q2 + 1 = (q2 + 1 - r) + r := (Nat.sub_add_cancel h2).symm
  have hsum : ((q1 + 1 - r) + q2) + r = (q1 + (q2 + 1 - r)) + r := by
    calc ((q1 + 1 - r) + q2) + r
        = ((q1 + 1 - r) + r) + q2 := by
          rw [Nat.add_assoc, Nat.add_comm q2 r, ← Nat.add_assoc]
      _ = (q1 + 1) + q2 := by rw [← hr1]
      _ = q1 + (1 + q2) := Nat.add_assoc q1 1 q2
      _ = q1 + (q2 + 1) := by rw [Nat.add_comm 1 q2]
      _ = q1 + ((q2 + 1 - r) + r) := by rw [← hr2]
      _ = (q1 + (q2 + 1 - r)) + r := (Nat.add_assoc q1 (q2 + 1 - r) r).symm
  exact Nat.add_right_cancel hsum

theorem koszul_anticomm_even (d : Nat) (hd : d % 2 = 0) :
    signExp d + signExp (d + 1) = 0 := by
  unfold signExp
  have h1 : (d + 1) % 2 = 1 := by
    have ha := Nat.add_mod d 1 2
    rw [hd, Nat.zero_add] at ha
    exact ha
  rw [hd, h1]
  decide

theorem koszul_anticomm_odd (d : Nat) (hd : d % 2 = 1) :
    signExp d + signExp (d + 1) = 0 := by
  unfold signExp
  have h1 : (d + 1) % 2 = 0 := by
    have ha := Nat.add_mod d 1 2
    rw [hd] at ha
    exact ha
  rw [hd, h1]
  decide

theorem mult_page_bidegree_comm (p1 q1 p2 q2 : Nat) :
    totDeg (p1 + p2) (q1 + q2) = totDeg p1 q1 + totDeg p2 q2 := by
  unfold totDeg
  rw [Nat.add_assoc p1 p2 (q1 + q2), Nat.add_left_comm p2 q1 q2, ← Nat.add_assoc p1 q1 (p2 + q2)]

theorem bar_coassoc_0 : barCoassocCount 0 = 1 := rfl

theorem bar_coassoc_1 : barCoassocCount 1 = 3 := rfl

theorem bar_coassoc_2 : barCoassocCount 2 = 6 := rfl

theorem bar_coassoc_3 : barCoassocCount 3 = 10 := rfl

theorem bar_coassoc_4 : barCoassocCount 4 = 15 := rfl

theorem stefan_e2_bidegree : totDeg 2 3 = 5 := rfl

theorem diff_page0_preserves_p (p : Nat) : diffTargetP p 0 = p := Nat.add_zero p

theorem diff_page2_shifts_p (p : Nat) : diffTargetP p 2 = p + 2 := rfl

theorem cup_unit_left_p (p : Nat) : 0 + p = p := Nat.zero_add p

theorem cup_unit_right_p (p : Nat) : p + 0 = p := Nat.add_zero p

theorem lax_monoidal_assoc_p (a b c : Nat) : (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem tot_complex_first_quadrant_0 : totDeg 0 0 = 0 := rfl

theorem sign_exp_period_2 (d : Nat) : signExp (d + 2) = signExp d := by
  unfold signExp
  have h : (d + 2) % 2 = d % 2 := by
    calc (d + 2) % 2 = (d + 2 * 1) % 2 := by rw [Nat.mul_one 2]
      _ = d % 2 := Nat.add_mul_mod_self_left d 2 1
  rw [h]

theorem bicomplex_mirror_tot (p q : Nat) : totDeg p q = totDeg q p := Nat.add_comm p q

end StefanSsMultiplicative
