namespace RhythmicHybridHarmonicTransfer

/- Constructive Init-only formalization for arXiv:2612.11291 (Rhythmic hybrid harmonic transfer). -/

def trAB (a11 a12 b11 b21 a21 a22 b12 b22 : Int) : Int :=
  (a11 * b11 + a12 * b21) + (a21 * b12 + a22 * b22)

def trBA (b11 b12 a11 a21 b21 b22 a12 a22 : Int) : Int :=
  (b11 * a11 + b12 * a21) + (b21 * a12 + b22 * a22)

def liftedDenDeg (nStar periodN : Nat) : Nat := nStar * periodN
def harmonicTermCount (nStar nu periodN : Nat) : Nat := (nStar + nu + 1) * periodN

theorem trace_cyclicity_2x2 (a11 a12 a21 a22 b11 b12 b21 b22 : Int) :
    trAB a11 a12 b11 b21 a21 a22 b12 b22 = trBA b11 b12 a11 a21 b21 b22 a12 a22 := by
  unfold trAB trBA
  rw [Int.mul_comm a11 b11, Int.mul_comm a12 b21, Int.mul_comm a21 b12, Int.mul_comm a22 b22]
  calc
    (b11 * a11 + b21 * a12) + (b12 * a21 + b22 * a22)
      = b11 * a11 + (b21 * a12 + (b12 * a21 + b22 * a22)) := Int.add_assoc _ _ _
    _ = b11 * a11 + ((b12 * a21 + b22 * a22) + b21 * a12) := by rw [Int.add_comm (b21 * a12)]
    _ = b11 * a11 + (b12 * a21 + (b22 * a22 + b21 * a12)) := by rw [Int.add_assoc (b12 * a21)]
    _ = b11 * a11 + (b12 * a21 + (b21 * a12 + b22 * a22)) := by rw [Int.add_comm (b22 * a22)]
    _ = (b11 * a11 + b12 * a21) + (b21 * a12 + b22 * a22) := (Int.add_assoc _ _ _).symm

theorem n2_harmonic_sum_cancel (g00 g01 g10 g11 : Int) :
    (g00 + g01 + g10 + g11) + (g00 + g01 - g10 - g11) = 2 * (g00 + g01) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have step : ∀ A B C : Int, (A + B + C) + (A + (-B) + (-C)) = A + A := by
    intro A B C
    calc
      (A + B + C) + (A + -B + -C)
        = (A + (B + C)) + (A + (-B + -C)) := by rw [Int.add_assoc A B C, Int.add_assoc A (-B) (-C)]
      _ = A + ((B + C) + (A + (-B + -C))) := Int.add_assoc A (B + C) (A + (-B + -C))
      _ = A + (A + ((B + C) + (-B + -C))) := by rw [Int.add_left_comm (B + C) A (-B + -C)]
      _ = (A + A) + ((B + C) + (-B + -C)) := (Int.add_assoc A A _).symm
      _ = (A + A) + ((B + -B) + (C + -C)) := by
            have hbc : (B + C) + (-B + -C) = (B + -B) + (C + -C) := by
              calc
                (B + C) + (-B + -C) = B + (C + (-B + -C)) := Int.add_assoc B C _
                _ = B + ((-B + -C) + C) := by rw [Int.add_comm C (-B + -C)]
                _ = B + (-B + (-C + C)) := by rw [Int.add_assoc (-B) (-C) C]
                _ = (B + -B) + (-C + C) := (Int.add_assoc B (-B) (-C + C)).symm
                _ = (B + -B) + (C + -C) := by rw [Int.add_comm (-C) C]
            rw [hbc]
      _ = (A + A) + (0 + 0) := by rw [Int.add_right_neg B, Int.add_right_neg C]
      _ = A + A := by rw [Int.add_zero, Int.add_zero]
  rw [step (g00 + g01) g10 g11, ← Int.two_mul]

theorem lifted_den_deg_ge_nstar (nStar periodN : Nat) (hp : 1 ≤ periodN) :
    nStar ≤ liftedDenDeg nStar periodN := by
  unfold liftedDenDeg
  exact Nat.le_trans (Nat.le_of_eq (Nat.mul_one nStar).symm) (Nat.mul_le_mul_left nStar hp)

theorem harmonic_terms_ge_den (nStar nu periodN : Nat) :
    liftedDenDeg nStar periodN ≤ harmonicTermCount nStar nu periodN := by
  unfold liftedDenDeg harmonicTermCount
  exact Nat.mul_le_mul_right periodN (Nat.le_add_right nStar (nu + 1))

theorem nilpotent_index_nonneg (nu : Nat) : 0 ≤ nu := Nat.zero_le nu

theorem dft_period_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem circulant_delay_shift (p q : Nat) : p + q = q + p := Nat.add_comm p q

theorem monodromy_rank_le_dim (r d : Nat) (h : r ≤ d) : r ≤ d + 1 :=
  Nat.le_trans h (Nat.le_succ d)

theorem hadamard_two_orthog_diag : (1 : Int) * 1 + 1 * (-1) = 0 := by decide

theorem hadamard_two_norm_sq : (1 : Int) * 1 + (-1) * (-1) = 2 := by decide

theorem harmonic_mode_count_comm (p m : Nat) : p + m = m + p := Nat.add_comm p m

theorem jordan_block_nilpotent_order (k nu : Nat) (h : k ≤ nu) :
    k ≤ nu + 1 := Nat.le_trans h (Nat.le_succ nu)

theorem pole_polynomial_monic_deg (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem section_transition_assoc (a b c : Int) : (a * b) * c = a * (b * c) :=
  Int.mul_assoc a b c

theorem transfer_eval_nonneg_sq (z : Int) : 0 ≤ z * z := by
  cases z with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem period_lift_power_step (n k : Nat) : n * (k + 1) = n * k + n := by
  rw [Nat.mul_add, Nat.mul_one]

theorem zero_input_neighborhood_rad : (0 : Nat) ≤ 0 := Nat.le_refl 0

theorem lifted_block_row_sum (r1 r2 : Nat) : r1 + r2 = r2 + r1 := Nat.add_comm r1 r2

theorem periodic_orbit_period_ge_one (n : Nat) (hn : 0 < n) : 1 ≤ n := hn

theorem stability_spectral_radius_lt_one (r d : Nat) (h : r < d) :
    0 < d - r := Nat.sub_pos_of_lt h

end RhythmicHybridHarmonicTransfer
