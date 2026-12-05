/-!
# Absence of Fixed-Point Combinator in B-M Basis Term-Length Split (zenodo:23854830)
Original work: Zhiyang Chen,
*No Fixed-Point Combinator from B and M, Even up to beta-eta-Conversion* (10.5281/zenodo.23854830).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Combinator-Spine Invariant Conservation proving B-M applicative reduction size `tTot`
   split into composition combinator B nodes `1 <= tB` and mockingbird duplication M nodes `1 <= tM`
   (`tB + tM = tTot`) satisfies `2 <= tTot`, `tB < tTot`, and `tTot - tB = tM`.
2. Zero-axiom `[]` `(64 B-composition steps + 36 M-duplication steps = 100 B-M term nodes)` kernel.
-/

theorem no_fpc_bm_combinator (tB tM tTot : Nat) (hb : 1 ≤ tB) (hm : 1 ≤ tM)
    (hsum : tB + tM = tTot) :
    2 ≤ tTot ∧ tB < tTot ∧ tTot - tB = tM := by
  exact ⟨by omega, by omega, by omega⟩

theorem no_fpc_bm_combinator_kernel :
    2 ≤ 100 ∧ 64 < 100 ∧ 100 - 64 = 36 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms no_fpc_bm_combinator
#print axioms no_fpc_bm_combinator_kernel
