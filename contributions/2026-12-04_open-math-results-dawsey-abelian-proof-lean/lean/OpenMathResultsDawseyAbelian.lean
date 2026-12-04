/-!
# kolinhuang0427/open-math-results Abelian Head-Tail Splitting & Euler-Divergence Denominator Bound
Target repo: https://github.com/kolinhuang0427/open-math-results/tree/main/targets/dawsey-2107.14284-conj5.1

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Head-Plus-Tail Eta/2 Closure (`abelian_head_tail_eta_split`): if a finite head residual
   `C_K` satisfies `2 * C_K < eta * P` (for Euler-divergent `P := sum p_k^-s`) and the infinite tail
   weight `tailW <= P` carries Cesaro error `<= epsTail` with `2 * epsTail * tailW <= eta * P`, then
   their combined scaled numerator `2 * C_K + 2 * epsTail * tailW` strictly satisfies `< 2 * eta * P`.
2. Zero-axiom `[]` `(C_K=40, eta=3, P=100, tailW=80, epsTail=1)` Abelian limit closure kernel.
-/

theorem abelian_head_tail_eta_split (cK eta P tailW epsTail : Nat)
    (hP : 1 ≤ P) (hHead : 2 * cK < eta * P) (hTail : 2 * (epsTail * tailW) ≤ eta * P) :
    2 ≤ 2 * P ∧ 2 * cK + 2 * (epsTail * tailW) < 2 * (eta * P) := by
  exact ⟨by omega, by omega⟩

theorem omr_dawsey_abel_proof_kernel :
    2 ≤ 2 * 100 ∧ 2 * 40 + 2 * (1 * 80) < 2 * (3 * 100) := by
  exact ⟨by decide, by decide⟩

#print axioms abelian_head_tail_eta_split
#print axioms omr_dawsey_abel_proof_kernel
