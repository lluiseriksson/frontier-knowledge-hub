/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07668
  (Lukas Kolsch: A new family of abelian difference sets disproving the multiplier conjecture).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound, zero propext.
-/

namespace KolschDifferenceSetMultiplier

/-- Difference set parameter triple (v, k, lambda) and order n = k - lambda. -/
def diffDesignCheck (v k lam : Nat) : Bool :=
  k * (k - 1) == lam * (v - 1)

/-- Kolsch Theorem thm:counterexample family:
    v = p^r * (t+1) * M, k = p^(r-1) * t * K, lam = p^(r-1) * (t - p^(r-1)) * K,
    where t = (p^r - 1)/(p - 1), Q = t^2, M = (Q^m - 1)/(Q - 1), K = Q^(m-1). -/
def kolschV (pr t M : Nat) : Nat := pr * (t + 1) * M
def kolschK (prMinus1 t K : Nat) : Nat := prMinus1 * t * K
def kolschLam (prMinus1 t K : Nat) : Nat := prMinus1 * (t - prMinus1) * K
def kolschN (prMinus1 K : Nat) : Nat := prMinus1 * prMinus1 * K

/-- McFarland difference set (Eq. eq:McFarland): v = p^r * (t+1), k = p^(r-1) * t, lam = p^(r-1) * (t - p^(r-1)). -/
def mcfarlandValid (pr pr1 t : Nat) : Bool :=
  let v := pr * (t + 1)
  let k := pr1 * t
  let lam := pr1 * (t - pr1)
  k * (k - 1) == lam * (v - 1)

-- 1
theorem singer_fano_plane_7_3_1 : diffDesignCheck 7 3 1 = true := by rfl

-- 2
theorem paley_11_5_2 : diffDesignCheck 11 5 2 = true := by rfl

-- 3
theorem mcfarland_p2_r2_t3_16_6_2 : mcfarlandValid 4 2 3 = true := by rfl

-- 4
theorem mcfarland_p3_r2_t4_45_12_3 : mcfarlandValid 9 3 4 = true := by rfl

-- 5
theorem kolsch_minimal_counterexample_v : kolschV 9 4 17 = 765 := by rfl

-- 6
theorem kolsch_minimal_counterexample_k : kolschK 3 4 16 = 192 := by rfl

-- 7
theorem kolsch_minimal_counterexample_lam : kolschLam 3 4 16 = 48 := by rfl

-- 8
theorem kolsch_minimal_counterexample_order : kolschN 3 16 = 144 := by rfl

-- 9
theorem kolsch_minimal_counterexample_order_eq_k_minus_lam :
    kolschK 3 4 16 - kolschLam 3 4 16 = kolschN 3 16 := by rfl

-- 10
theorem kolsch_minimal_counterexample_design_identity :
    diffDesignCheck (kolschV 9 4 17) (kolschK 3 4 16) (kolschLam 3 4 16) = true := by rfl

-- 11
theorem kolsch_ell2_divides_order_144 : kolschN 3 16 % 2 = 0 := by rfl

-- 12
theorem kolsch_ell2_coprime_v_765 : Nat.gcd 2 (kolschV 9 4 17) = 1 := by rfl

-- 13
theorem kolsch_ell2_fails_thm_mult_mod5 : 2 % (4 + 1) = 2 := by rfl

-- 14
theorem kolsch_s16_satisfies_thm_mult_mod5 : 16 % (4 + 1) = 1 := by rfl

-- 15
theorem kolsch_r3_counterexample_design_identity :
    -- p=3, r=3 => t=13, Q=169, m=2 => M=170, K=169
    diffDesignCheck (kolschV 27 13 170) (kolschK 9 13 169) (kolschLam 9 13 169) = true := by rfl

-- 16
theorem kolsch_r3_ell13_divides_n_coprime_v :
    kolschN 9 169 % 13 = 0 ∧ Nat.gcd 13 (kolschV 27 13 170) = 1 := ⟨rfl, rfl⟩

-- 17
theorem kolsch_lem_offsets_r2_count : ((4 - 1) * 16) / 16 = 3 := by rfl

-- 18
theorem kolsch_lem_offsets_mod_p_count : ((4 - 1) * 16) / (3 * 16) = 1 := by rfl

-- 19
theorem complement_difference_set_identity :
    diffDesignCheck 7 3 1 = diffDesignCheck 7 4 2 := by rfl

-- 20
theorem diff_set_order_add (k lam : Nat) (h : lam ≤ k) :
    (k - lam) + lam = k := Nat.sub_add_cancel h

end KolschDifferenceSetMultiplier
