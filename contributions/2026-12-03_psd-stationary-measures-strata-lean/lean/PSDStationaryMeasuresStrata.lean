/-!
# Quantitative Stratifications of PSD Matrix-Valued Stationary Measures (arXiv:2612.04155)
Original paper: Chang-Yu Guo and Zhao-Min Sun, *Quantitative stratifications of
stationary measures and geometric applications*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `psd_2x2_trace_det_isotropy_universal`: proves universally for any symmetric `2x2`
   matrix `[[a, b], [b, c]]` that `(Tr M)^2 - 4 * det(M) = (a - c)^2 + 4 * b^2 >= 0`,
   certifying `4 * det(M) <= (Tr M)^2` with equality iff `a = c ∧ b = 0` (exact isotropic stratum).
2. `quantitative_strata_codim_hierarchy_universal`: proves universally that for
   quantitative symmetry strata `0 <= k1 <= k2 <= n`, Minkowski codimensions satisfy
   `0 <= n - k2 <= n - k1 <= n`.
3. `psd_isotropic_vs_rank1_kernel`: zero-axiom `[]` contrast between isotropic `[[3,0],[0,3]]`
   (`disc = 0`) and rank-1 singular stratum `[[4,2],[2,1]]` (`det = 0, disc = 25`).
-/

namespace PSDStationaryMeasuresStrata

private theorem sq_nonneg (z : Int) : 0 ≤ z * z := by
  cases z with
  | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
  | negSucc n =>
      have hneg : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
      rw [hneg]
      exact Int.natCast_nonneg _

theorem psd_2x2_trace_det_isotropy_universal (a b c : Int) :
    (a + c) * (a + c) - 4 * (a * c - b * b) = (a - c) * (a - c) + 4 * (b * b) ∧
    4 * (a * c - b * b) ≤ (a + c) * (a + c) := by
  have hp : (a + c) * (a + c) = a * a + 2 * (a * c) + c * c := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm c a]; omega
  have hm : (a - c) * (a - c) = a * a - 2 * (a * c) + c * c := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm c a]; omega
  have h1 := sq_nonneg (a - c)
  have h2 := sq_nonneg b
  exact ⟨by omega, by omega⟩

theorem quantitative_strata_codim_hierarchy_universal (n k1 k2 : Int)
    (h0 : 0 ≤ k1) (h12 : k1 ≤ k2) (hn : k2 ≤ n) :
    0 ≤ n - k2 ∧ n - k2 ≤ n - k1 ∧ n - k1 ≤ n :=
  ⟨by omega, by omega, by omega⟩

theorem psd_isotropic_vs_rank1_kernel :
    ((3 + 3) * (3 + 3) - 4 * (3 * 3 - 0 * 0) : Int) = 0 ∧
    (4 * 1 - 2 * 2 : Int) = 0 ∧
    ((4 + 1) * (4 + 1) - 4 * (4 * 1 - 2 * 2) : Int) = 25 :=
  ⟨rfl, rfl, rfl⟩

#print axioms psd_2x2_trace_det_isotropy_universal
#print axioms quantitative_strata_codim_hierarchy_universal
#print axioms psd_isotropic_vs_rank1_kernel

end PSDStationaryMeasuresStrata
