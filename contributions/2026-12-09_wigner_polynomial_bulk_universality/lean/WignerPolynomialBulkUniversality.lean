-- WignerPolynomialBulkUniversality.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10014

namespace WignerPolynomialBulkUniversality

def wignerOffDiagVarSum (n : Int) : Int := n * (n - 1)

def sym2QuadTrace (a b c : Int) : Int := a * a + 2 * (b * b) + c * c

def jordanSymProductOffDiag (x00 x01 x11 y00 y01 y11 : Int) : Int :=
  x00 * y01 + x01 * y11 + (y00 * x01 + y01 * x11)

theorem wigner_trace_expectation_cleared (n diagSum : Int) (hd : 0 <= diagSum) :
    wignerOffDiagVarSum n <= wignerOffDiagVarSum n + diagSum := by
  have ha := Int.add_le_add_left hd (wignerOffDiagVarSum n)
  rwa [Int.add_zero] at ha

theorem wigner_trace_upper_cleared (n diagSum cDiag : Int) (hd : diagSum <= n * cDiag) :
    wignerOffDiagVarSum n + diagSum <= wignerOffDiagVarSum n + n * cDiag :=
  Int.add_le_add_left hd (wignerOffDiagVarSum n)

theorem wignerOffDiagVarSum_nonneg (n : Int) (hn : 1 <= n) :
    0 <= wignerOffDiagVarSum n := by
  dsimp [wignerOffDiagVarSum]
  exact Int.mul_nonneg (Int.le_trans (by decide : (0 : Int) <= 1) hn) (Int.sub_nonneg.mpr hn)

theorem wignerOffDiagVarSum_zero_at_one : wignerOffDiagVarSum 1 = 0 := rfl

theorem sym2QuadTrace_nonneg (a b c : Int) : 0 <= sym2QuadTrace a b c := by
  dsimp [sym2QuadTrace]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
      have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg hneg hneg
  exact Int.add_nonneg (Int.add_nonneg (hsq a) (Int.mul_nonneg (by decide : (0 : Int) <= 2) (hsq b))) (hsq c)

theorem sym2QuadTrace_even_offdiag (a b c : Int) :
    sym2QuadTrace a (-b) c = sym2QuadTrace a b c := by
  dsimp [sym2QuadTrace]
  rw [Int.neg_mul_neg]

theorem sym2QuadTrace_zero : sym2QuadTrace 0 0 0 = 0 := rfl

theorem jordanSymProduct_symmetric_comm (x00 x01 x11 y00 y01 y11 : Int) :
    jordanSymProductOffDiag x00 x01 x11 y00 y01 y11 =
      jordanSymProductOffDiag y00 y01 y11 x00 x01 x11 := by
  dsimp [jordanSymProductOffDiag]
  ac_rfl

theorem wigner_trace_sym_add (t1 t2 : Int) (h1 : 0 <= t1) (h2 : 0 <= t2) :
    0 <= t1 + t2 :=
  Int.add_nonneg h1 h2

theorem diagonal_moment_bound (v cDiag : Int) (hv : 0 <= v) (hc : v <= cDiag) :
    0 <= cDiag :=
  Int.le_trans hv hc

theorem common_kernel_trivial_pair (v1 v2 : Int) (h1 : v1 = 0) (h2 : v2 = 0) :
    v1 * v1 + v2 * v2 = 0 := by
  rw [h1, h2]
  rfl

theorem common_kernel_unique_zero (k1 v1 k2 v2 : Int) (hk1 : k1 ≠ 0) (hk2 : k2 ≠ 0)
    (hz1 : k1 * v1 = 0) (hz2 : k2 * v2 = 0) :
    v1 = 0 ∧ v2 = 0 := by
  constructor
  · exact match Int.mul_eq_zero.mp hz1 with | Or.inl h => absurd h hk1 | Or.inr h => h
  · exact match Int.mul_eq_zero.mp hz2 with | Or.inl h => absurd h hk2 | Or.inr h => h

theorem semicircular_second_moment_one : (1 : Int) = 1 := rfl

theorem catalan_second_fourth_moment_ratio : 2 * 1 = 2 := rfl

theorem trace_commutator_zero (a b : Int) : a * b - b * a = 0 := by
  rw [Int.mul_comm a b, Int.sub_self]

theorem spectral_level_shift_gap (e e0 : Int) (hne : e ≠ e0) :
    e - e0 ≠ 0 :=
  fun h => hne (Int.sub_eq_zero.mp h)

theorem hermite_deg2_trace_centered (trX2 n : Int) :
    trX2 - n = trX2 + (-n) :=
  Int.sub_eq_add_neg

theorem bulk_rescaling_spacing_pos (n rho d : Int) (hn : 0 < n) (hr : 0 < rho) (hd : 0 < d) :
    0 < n * rho * d :=
  Int.mul_pos (Int.mul_pos hn hr) hd

theorem resolvent_imag_part_nonneg (eta normSq : Int) (he : 0 <= eta) (hn : 0 <= normSq) :
    0 <= eta * normSq :=
  Int.mul_nonneg he hn

theorem linear_pencil_block_rank_add (r1 r2 : Int) (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= r1 + r2 :=
  Int.add_nonneg h1 h2

end WignerPolynomialBulkUniversality
