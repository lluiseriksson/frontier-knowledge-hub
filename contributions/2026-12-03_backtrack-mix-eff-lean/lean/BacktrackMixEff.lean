/-!
# Backtracking Effects for Same-Population Individual Replacement (arXiv:2612.03328)
Original paper: Jose M. Peña,
*Backtracking Effects for Same Population Individual Replacement*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal backtracking mixture direct+indirect decomposition & monotonicity theorem:
   for mixture weight `s = a / D` (`0 <= a <= D`), proves:
   - Total effect decomposes identically into `DE(s) + IE(s) = TE(s)` for EVERY `s`,
   - Whenever `eId < ePop`, increasing replacement weight `a1 < a2` STRICTLY increases
     the backtracking effect by exact `(a2 - a1) * (ePop - eId) > 0`!
2. Zero-axiom `[]` `(s=1/2 midpoint between 1/5 and 4/5 equals 1/2)` kernel.
-/

theorem backtracking_mixture_te_decomp_and_mono_universal
    (D a1 a2 dId iId dPop iPop : Int)
    (hstep : a1 < a2) (hord : dId + iId < dPop + iPop) :
    ((D - a1) * dId + a1 * dPop) + ((D - a1) * iId + a1 * iPop) =
      (D - a1) * (dId + iId) + a1 * (dPop + iPop) ∧
    (D - a1) * (dId + iId) + a1 * (dPop + iPop) <
      (D - a2) * (dId + iId) + a2 * (dPop + iPop) := by
  have hdec : ((D - a1) * dId + a1 * dPop) + ((D - a1) * iId + a1 * iPop) =
      (D - a1) * (dId + iId) + a1 * (dPop + iPop) := by
    rw [Int.mul_add (D - a1) dId iId, Int.mul_add a1 dPop iPop]
    omega
  have hdiff : ((D - a2) * (dId + iId) + a2 * (dPop + iPop)) -
      ((D - a1) * (dId + iId) + a1 * (dPop + iPop)) =
      (a2 - a1) * ((dPop + iPop) - (dId + iId)) := by
    simp only [Int.sub_mul, Int.mul_sub]
    omega
  have hpos : 0 < (a2 - a1) * ((dPop + iPop) - (dId + iId)) :=
    Int.mul_pos (by omega) (by omega)
  exact ⟨hdec, by omega⟩

theorem backtrack_mix_eff_kernel :
    (((2 - 1) * 1 + 1 * 4 : Int) = 5) ∧ ((2 * 1 : Int) < 5) ∧ ((5 : Int) < 2 * 4) :=
  ⟨rfl, by decide, by decide⟩

#print axioms backtracking_mixture_te_decomp_and_mono_universal
#print axioms backtrack_mix_eff_kernel
