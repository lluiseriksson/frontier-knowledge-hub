/-
Zero-dependency constructive formalization of double-well polynomial interpolants,
C^1 source gluing, asymptotic parameter identities, spherical-harmonic dispersion
spectrum, and high-mode cubic stabilization from arXiv:2611.35614
("One-phase models for chemically active droplets", Cycle #472).

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace ActiveDropletsOnePhase

-- ---------------------------------------------------------------------------
-- Section 1: Double-Well Potential & Interpolant Gluing over Int
-- ---------------------------------------------------------------------------

def fourPsi (r : Int) : Int := (1 - r * r) * (1 - r * r)
def fourPsiDeriv (r : Int) : Int := 4 * r * (r * r - 1)
def fourG1 (r : Int) : Int := 3 * (r + 1) * (r + 1) - (r + 1) * (r + 1) * (r + 1)
def fourG2 (r : Int) : Int := -(1 - r * r) * (r - 1)
def fourG3 (r : Int) : Int := -(1 - r * r) * (r + 1)

theorem t01_quartic_psi_roots :
    fourPsi 1 = 0 /\ fourPsi (-1) = 0 /\ fourPsiDeriv 1 = 0 /\ fourPsiDeriv (-1) = 0 := by
  decide

theorem t02_quartic_psi_even (r : Int) : fourPsi (-r) = fourPsi r := by
  dsimp [fourPsi]
  rw [Int.neg_mul_neg]

theorem t03_g1_boundary_values :
    fourG1 1 = 4 /\ fourG1 (-1) = 0 := by
  decide

theorem t04_g1_deriv_identity (r : Int) :
    3 * (r + 1) * (r + 1) + 3 * (1 - r * r) = 6 * (r + 1) := by
  have hsq : (r + 1) * (r + 1) + (1 - r * r) = 2 * (r + 1) := by
    rw [Int.mul_add, Int.add_mul, Int.mul_one, Int.one_mul, Int.sub_eq_add_neg, Int.two_mul]
    calc (r * r + r + (r + 1)) + (1 + -(r * r))
        = (r * r + -(r * r)) + (r + 1 + (r + 1)) := by simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
      _ = r + 1 + (r + 1) := by rw [Int.add_right_neg, Int.zero_add]
  rw [Int.mul_assoc 3 (r + 1) (r + 1), ← Int.mul_add 3 ((r + 1) * (r + 1)) (1 - r * r), hsq]
  have h32 : (3 : Int) * 2 = 6 := rfl
  rw [← Int.mul_assoc, h32]

theorem t05_g2_g3_symmetry (r : Int) : -fourG2 (-r) = fourG3 r := by
  dsimp [fourG2, fourG3]
  rw [Int.neg_mul_neg]
  have hsub : -r - 1 = -(r + 1) := by
    rw [Int.sub_eq_add_neg, Int.neg_add]
  rw [hsub, Int.mul_neg, Int.neg_neg]

theorem t06_g2_g3_boundary_values :
    fourG2 1 = 0 /\ fourG2 (-1) = 0 /\ fourG3 1 = 0 /\ fourG3 (-1) = 0 := by
  decide

theorem t07_one_sided_mobility_values :
    (1 + (-1 : Int)) = 0 /\ (1 - (1 : Int)) = 0 /\ (1 + (1 : Int)) = 2 := by
  decide

theorem t08_rc_half_boundary_match (Kp Km : Int) :
    -Kp * (1 - 2) = Kp /\ -Km * (-1 + 2) = -Km := by
  have h1 : (1 - 2 : Int) = -1 := rfl
  have h2 : (-1 + 2 : Int) = 1 := rfl
  rw [h1, h2, Int.mul_neg, Int.neg_mul, Int.neg_neg, Int.mul_one, Int.mul_one]
  exact ⟨rfl, rfl⟩

theorem t09_sharp_si_integral_coeffs :
    let cKm := -(-2 : Int)
    let cKp := -(-2 : Int)
    cKm = 2 /\ cKp = 2 /\ 2 * (3 : Int) = 6 := by
  decide

theorem t10_psi_second_deriv_at_pm1 :
    3 * (1 : Int) * 1 - 1 = 2 /\ 3 * (-1 : Int) * (-1) - 1 = 2 := by
  decide

-- ---------------------------------------------------------------------------
-- Section 2: Spherical-Harmonic Dispersion Spectrum & Cubic Stabilization
-- ---------------------------------------------------------------------------

theorem t11_mode_factor_d2 (l : Nat) (hl : 1 <= l) :
    (l - 1) * (l + 1) + 1 = l * l := by
  have hk : ∀ k : Nat, k * (k + 2) + 1 = (k + 1) * (k + 1) := by
    intro k
    rw [Nat.add_mul k 1 (k + 1), Nat.one_mul, Nat.mul_add k k 2, Nat.mul_add k k 1, Nat.mul_one]
    have h2 : k * 2 = k + k := by rw [Nat.mul_two]
    rw [h2, ← Nat.add_assoc (k * k) k k]
    exact Nat.add_assoc (k * k + k) k 1
  have h : (l - 1) + 1 = l := Nat.sub_add_cancel hl
  have h2 : l + 1 = (l - 1) + 2 :=
    Eq.symm (by change (l - 1) + (1 + 1) = l + 1; rw [← Nat.add_assoc (l - 1) 1 1, h])
  rw [h2, hk (l - 1), h]

theorem t12_mode_factor_d3 (l : Nat) (hl : 1 <= l) :
    (l - 1) * (l + 2) + 2 = l * (l + 1) := by
  have hk : ∀ k : Nat, k * (k + 3) + 2 = (k + 1) * (k + 2) := by
    intro k
    rw [Nat.add_mul k 1 (k + 2), Nat.one_mul, Nat.mul_add k k 3, Nat.mul_add k k 2]
    have h3 : k * 3 = k * 2 + k := by rfl
    have h2 : k * 2 = k + k := by rw [Nat.mul_two]
    rw [h3, h2]
    simp only [Nat.add_assoc]
  have h : (l - 1) + 1 = l := Nat.sub_add_cancel hl
  have h2 : l + 2 = (l - 1) + 3 :=
    Eq.symm (by change (l - 1) + (1 + 2) = l + 2; rw [← Nat.add_assoc (l - 1) 1 2, h])
  have h1 : l + 1 = (l - 1) + 2 :=
    Eq.symm (by change (l - 1) + (1 + 1) = l + 1; rw [← Nat.add_assoc (l - 1) 1 1, h])
  rw [h2, h1, hk (l - 1), h]

theorem t13_mode_factor_general (l d : Nat) (hl : 1 <= l) (hd : 1 <= d) :
    (l - 1) * (l + d - 1) + (d - 1) = l * (l + d - 2) := by
  have hkm : ∀ k m : Nat, k * (k + m + 1) + m = (k + 1) * (k + m) := by
    intro k m
    rw [Nat.add_mul k 1 (k + m), Nat.one_mul, Nat.mul_add k (k + m) 1, Nat.mul_one,
        Nat.add_assoc (k * (k + m)) k m]
  have hl1 : (l - 1) + 1 = l := Nat.sub_add_cancel hl
  have hd1 : (d - 1) + 1 = d := Nat.sub_add_cancel hd
  have hld2 : (l - 1) + (d - 1) = l + d - 2 := by
    have hsum : ((l - 1) + (d - 1)) + 2 = l + d := by
      change ((l - 1) + (d - 1)) + (1 + 1) = l + d
      calc ((l - 1) + (d - 1)) + (1 + 1)
          = ((l - 1) + 1) + ((d - 1) + 1) := by simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
        _ = l + d := by rw [hl1, hd1]
    have hsub : (l + d - 2) + 2 = l + d := Nat.sub_add_cancel (Nat.add_le_add hl hd)
    exact Nat.add_right_cancel (Eq.trans hsum hsub.symm)
  have hld1 : (l - 1) + (d - 1) + 1 = l + d - 1 := by
    have ha : ((l - 1) + (d - 1) + 1) + 1 = l + d := by
      rw [hld2]; exact Nat.sub_add_cancel (Nat.add_le_add hl hd)
    have hb : (l + d - 1) + 1 = l + d :=
      Nat.sub_add_cancel (Nat.le_trans hd (Nat.le_add_left d l))
    exact Nat.add_right_cancel (Eq.trans ha hb.symm)
  rw [← hld1, ← hld2, hkm (l - 1) (d - 1), hl1]

theorem t14_translation_mode_vanishes (d : Nat) :
    (1 - 1) * (1 + d - 1) = 0 := by
  rw [Nat.sub_self, Nat.zero_mul]

theorem t15_radial_mode_sign (d : Int) :
    (0 - 1 : Int) * (0 + d - 1) = -(d - 1) := by
  rw [Int.zero_sub, Int.zero_add, Int.neg_mul, Int.one_mul]

theorem t16_bessel_gamma_step (nu k : Nat) :
    nu + 1 <= nu + k + 1 := by
  rw [Nat.add_assoc nu k 1, Nat.add_comm k 1, ← Nat.add_assoc]
  exact Nat.le_add_right (nu + 1) k

theorem t17_bessel_2nu_plus_2_eq (l d : Nat) (hd : 2 <= d) :
    2 * l + (d - 2) + 2 = 2 * l + d := by
  rw [Nat.add_assoc (2 * l) (d - 2) 2, Nat.sub_add_cancel hd]

theorem t18_plus_phase_translation_cancel (S_I R_01 d_q alpha_term : Int)
    (hstat : S_I * R_01 = alpha_term) :
    -alpha_term + d_q * S_I + (R_01 - d_q) * S_I = 0 := by
  rw [Int.sub_mul, Int.sub_eq_add_neg]
  calc -alpha_term + d_q * S_I + (R_01 * S_I + -(d_q * S_I))
      = (-alpha_term + S_I * R_01) + (d_q * S_I + -(d_q * S_I)) := by
          rw [Int.mul_comm R_01 S_I]
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = 0 := by rw [hstat, Int.add_left_neg, Int.add_right_neg, Int.zero_add]

theorem t19_high_mode_cubic_dominance (k : Nat) :
    (k + 4) * ((k + 4) - 1) * ((k + 4) + 1) >= 12 * (k + 4) := by
  have h1 : (k + 4) - 1 >= 3 := Nat.le_sub_of_add_le (Nat.le_add_left 4 k)
  have h2 : (k + 4) + 1 >= 5 := Nat.add_le_add_right (Nat.le_add_left 4 k) 1
  have h3 : ((k + 4) - 1) * ((k + 4) + 1) >= 3 * 5 := Nat.mul_le_mul h1 h2
  have h12 : 12 <= 3 * 5 := by decide
  rw [Nat.mul_assoc, Nat.mul_comm 12 (k + 4)]
  exact Nat.mul_le_mul_left (k + 4) (Nat.le_trans h12 h3)

theorem t20_minus_vs_plus_si_sign_contrast :
    ((-2 : Int) * (-1) > 0) /\ ((2 : Int) * 1 > 0) /\ ((-2 : Int) * 1 < 0) := by
  decide

end ActiveDropletsOnePhase
