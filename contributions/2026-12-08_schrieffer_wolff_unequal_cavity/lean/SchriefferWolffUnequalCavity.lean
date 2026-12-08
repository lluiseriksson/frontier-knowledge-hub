namespace SchriefferWolffUnequalCavity

/-- Doubled second-order SW term `2 * sv + (-sv)` representing `[S, V] + 1/2 [S, [S, H0]]`. -/
def swDoubleReduce (sv : Int) : Int := 2 * sv + (-sv)

/-- Unequal-coupling effective flip-flop numerator `g1 * g2 * (d1 + d2)`. -/
def effExchangeNum (g1 g2 d1 d2 : Int) : Int := g1 * g2 * (d1 + d2)

/-- First-order generator condition residual `vVal + sh0`. -/
def swGenResidual (vVal sh0 : Int) : Int := vVal + sh0

theorem swDoubleReduce_eq (sv : Int) : swDoubleReduce sv = sv := by
  dsimp [swDoubleReduce]
  rw [Int.two_mul, Int.add_assoc sv sv (-sv), Int.add_right_neg, Int.add_zero]

theorem swDoubleReduce_neg (sv : Int) : swDoubleReduce (-sv) = -sv :=
  swDoubleReduce_eq (-sv)

theorem swGenResidual_zero {vVal sh0 : Int} (h : sh0 = -vVal) :
    swGenResidual vVal sh0 = 0 := by
  dsimp [swGenResidual]
  rw [h, Int.add_right_neg]

theorem effExchangeNum_coupling_symm (g1 g2 d1 d2 : Int) :
    effExchangeNum g2 g1 d1 d2 = effExchangeNum g1 g2 d1 d2 := by
  dsimp [effExchangeNum]
  rw [Int.mul_comm g2 g1]

theorem effExchangeNum_detuning_symm (g1 g2 d1 d2 : Int) :
    effExchangeNum g1 g2 d2 d1 = effExchangeNum g1 g2 d1 d2 := by
  dsimp [effExchangeNum]
  rw [Int.add_comm d2 d1]

theorem effExchangeNum_equal_detuning (g1 g2 d : Int) :
    effExchangeNum g1 g2 d d = 2 * (g1 * g2 * d) := by
  dsimp [effExchangeNum]
  rw [← Int.two_mul d, Int.mul_comm 2 d, ← Int.mul_assoc (g1 * g2) d 2, Int.mul_comm (g1 * g2 * d) 2]

theorem effExchangeNum_pos {g1 g2 d1 d2 : Int}
    (hg1 : 0 < g1) (hg2 : 0 < g2) (hd1 : 0 < d1) (hd2 : 0 < d2) :
    0 < effExchangeNum g1 g2 d1 d2 := by
  dsimp [effExchangeNum]
  exact Int.mul_pos (Int.mul_pos hg1 hg2) (Int.add_pos hd1 hd2)

theorem lie_bracket_antisymm (ab ba : Int) : ab - ba = -(ba - ab) :=
  (Int.neg_sub ba ab).symm

theorem lie_bracket_self_zero (a : Int) : a - a = 0 := Int.sub_self a

theorem anti_hermitian_diag_zero (s : Int) (h : s = -s) : s + s = 0 := by
  have h1 : s + (-s) = 0 := Int.add_right_neg s
  rw [← h] at h1
  exact h1

theorem dispersive_coupling_product_nonneg {g1 g2 : Int} (h1 : 0 <= g1) (h2 : 0 <= g2) :
    0 <= g1 * g2 := Int.mul_nonneg h1 h2

theorem cavity_detuning_gap_nonneg {d1 d2 : Int} (h : d1 <= d2) :
    0 <= d2 - d1 := Int.sub_nonneg.mpr h

theorem propagator_sq_unit_norm_pos {om : Int} (h : 0 < om) :
    0 < om * om := Int.mul_pos h h

theorem excitation_manifold_size : (1 : Nat) + 2 = 3 := rfl

theorem two_qubit_hilbert_dim : (2 : Nat) * 2 = 4 := rfl

theorem bch_order_advance (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem swap_parity_sign_neg (a : Int) : -(-a) = a := Int.neg_neg a

theorem bell_state_entangle_time_pos {t : Int} (ht : 0 < t) : 0 < 2 * t :=
  Int.mul_pos (by decide : (0 : Int) < 2) ht

theorem lamb_shift_sum_assoc (s1 s2 s3 : Int) : s1 + s2 + s3 = s1 + (s2 + s3) :=
  Int.add_assoc s1 s2 s3

theorem fidelity_defect_nonneg {f hi : Int} (h : f <= hi) : 0 <= hi - f :=
  Int.sub_nonneg.mpr h

end SchriefferWolffUnequalCavity
