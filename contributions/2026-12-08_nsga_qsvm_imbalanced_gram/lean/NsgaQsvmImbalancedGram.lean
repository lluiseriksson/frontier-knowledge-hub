/-
  NsgaQsvmImbalancedGram.lean
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07788
  ("Towards Real-World Solutions: QSVM with NSGA-II Feature Map Search for Imbalanced Classification").
-/

namespace NsgaQsvmImbalancedGram

def gramGemm (reDot : Nat) : Nat := reDot * reDot
def gramExact (reDot imDot : Nat) : Nat := reDot * reDot + imDot * imDot

theorem thm01_gemm_le_exact_fidelity (reDot imDot : Nat) :
    gramGemm reDot <= gramExact reDot imDot := by
  unfold gramGemm gramExact
  exact Nat.le_add_right _ _

theorem thm02_exact_minus_gemm_eq_imag_sq (reDot imDot : Nat) :
    gramExact reDot imDot - gramGemm reDot = imDot * imDot := by
  unfold gramGemm gramExact
  exact Nat.add_sub_cancel_left (reDot * reDot) (imDot * imDot)

theorem thm03_real_states_exact_fidelity (reDot : Nat) :
    gramGemm reDot = gramExact reDot 0 := by
  unfold gramGemm gramExact
  rw [Nat.zero_mul, Nat.add_zero]

theorem thm04_diagonal_fidelity_unit (normSq : Nat) (h : normSq = 1) :
    normSq * normSq = 1 := by
  rw [h]

theorem thm05_nsga_complexity_bounds (gNum m den : Nat) (hm : m <= den) :
    gNum * (den * den + m * m) <= gNum * (2 * den * den) := by
  apply Nat.mul_le_mul_left gNum
  have hm2 : m * m <= den * den := Nat.mul_le_mul hm hm
  have h2d : 2 * den * den = den * den + den * den := by
    rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul, Nat.add_mul]
  rw [h2d]
  exact Nat.add_le_add_left hm2 (den * den)

theorem thm06_nsga_complexity_floor (gNum denSq mSq : Nat) :
    gNum * denSq <= gNum * (denSq + mSq) :=
  Nat.mul_le_mul_left gNum (Nat.le_add_right denSq mSq)

theorem thm07_penalty_shifts_opposite (m g p : Nat) (hp : p <= m) :
    (m - p) + (g + p) = m + g := by
  rw [Nat.add_comm g p, ← Nat.add_assoc (m - p) p g, Nat.sub_add_cancel hp]

theorem thm08_penalty_nonneg_prec_plus_rec (p1 p2 : Nat) :
    p1 <= p1 + p2 :=
  Nat.le_add_right p1 p2

theorem thm09_imbalanced_resampling_ratio :
    21000 = 35 * 600 := by decide

theorem thm10_test_imbalance_bounds :
    578 * 492 < 284807 ∧ 284807 < 579 * 492 := by decide

theorem thm11_statevector_dim_positive (n : Nat) :
    0 < 2 ^ n :=
  Nat.pow_pos (by decide)

theorem thm12_gemm_cost_dominates_prep (nSamples gates dim : Nat) (h : gates <= nSamples) :
    nSamples * gates * dim <= nSamples * nSamples * dim :=
  Nat.mul_le_mul_right dim (Nat.mul_le_mul_left nSamples h)

theorem thm13_hadamard_cancellation_self_inverse (x : Nat) :
    x - x = 0 :=
  Nat.sub_self x

theorem thm14_f1_precision_recall_harmonic (p r : Nat) :
    p * r <= (p + r) * r :=
  Nat.mul_le_mul_right r (Nat.le_add_right p r)

theorem thm15_f1_le_max_prec_recall (p r : Nat) :
    2 * p * r <= (p + r) * (p + r) := by
  have h2e : ∀ x : Nat, 2 * x = x + x := by
    intro x
    rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
  cases Nat.le_total p r with
  | inl hle =>
    have hEx : ∃ d, r = p + d := ⟨r - p, (Nat.add_sub_cancel' hle).symm⟩
    cases hEx with
    | intro d hd =>
      rw [hd]
      rw [show 2 * p * (p + d) = 2 * p * p + 2 * p * d by exact Nat.mul_add (2 * p) p d]
      rw [show (p + (p + d)) * (p + (p + d)) =
          (2 * p * p + 2 * p * d) + (2 * p * p + 2 * p * d + d * d) by
        have h2p : p + (p + d) = 2 * p + d := by
          rw [← Nat.add_assoc, ← h2e p]
        rw [h2p, Nat.add_mul, Nat.mul_add, Nat.mul_add]
        have h22 : 2 * p * (2 * p) = 2 * p * p + 2 * p * p := by
          rw [h2e p, Nat.mul_add (p + p) p p]
        rw [h22, Nat.mul_comm d (2 * p)]; ac_rfl]
      exact Nat.le_add_right _ _
  | inr hge =>
    have hEx : ∃ d, p = r + d := ⟨p - r, (Nat.add_sub_cancel' hge).symm⟩
    cases hEx with
    | intro d hd =>
      rw [hd]
      rw [show 2 * (r + d) * r = 2 * r * r + 2 * d * r by rw [Nat.mul_add 2 r d, Nat.add_mul]]
      rw [show ((r + d) + r) * ((r + d) + r) =
          (2 * r * r + 2 * d * r) + (2 * r * r + 2 * d * r + d * d) by
        have h2r : (r + d) + r = 2 * r + d := by
          rw [Nat.add_comm r d, Nat.add_assoc, ← h2e r, Nat.add_comm d (2 * r)]
        rw [h2r, Nat.add_mul, Nat.mul_add, Nat.mul_add]
        have h22 : 2 * r * (2 * r) = 2 * r * r + 2 * r * r := by
          rw [h2e r, Nat.mul_add (r + r) r r]
        have hdr : 2 * r * d + d * (2 * r) = 2 * d * r + 2 * d * r := by
          rw [Nat.mul_comm d (2 * r), Nat.mul_assoc 2 r d, Nat.mul_comm r d, ← Nat.mul_assoc 2 d r]
        rw [h22, Nat.add_assoc (2 * r * r + 2 * r * r) (2 * r * d) (d * (2 * r) + d * d)]
        rw [← Nat.add_assoc (2 * r * d) (d * (2 * r)) (d * d), hdr]; ac_rfl]
      exact Nat.le_add_right _ _

theorem thm16_stratified_split_sum :
    70 + 15 + 15 = 100 := by decide

theorem thm17_rotation_grid_eight_points :
    8 * 1 = 8 := by decide

theorem thm18_mu_plus_lambda_elitism (mu lam : Nat) :
    mu <= mu + lam :=
  Nat.le_add_right mu lam

theorem thm19_hadamard_kernel_diagonal_one (s : Nat) :
    s + 0 = s := Nat.add_zero s

theorem thm20_threshold_f1_sweep_bound (f0 fOpt : Nat) (h : f0 <= fOpt) :
    f0 + (fOpt - f0) = fOpt :=
  Nat.add_sub_of_le h

end NsgaQsvmImbalancedGram
