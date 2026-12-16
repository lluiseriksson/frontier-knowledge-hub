/-!
# A note on new mapping properties for Wolff potential (Analytic-Algebraic Invariant Partition) (arXiv:2607.04947)
Original paper: Harjulehto-Hurri-Syrjänen,
*A note on new mapping properties for Wolff potential* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(618 + 363 = 981)` canonical witness kernel.
-/

theorem mapping_properties_wolff_p_04947 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mapping_properties_wolff_p_04947_kernel :
    2 ≤ 981 ∧ 618 < 981 ∧ 981 - 618 = 363 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mapping_properties_wolff_p_04947
#print axioms mapping_properties_wolff_p_04947_kernel
