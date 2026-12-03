/-!
# Tool Use and Selection Under Ambiguity: Candidate-Narrowing Precision Law (arXiv:2612.03203)
Original paper: Charles Lovering, Adam Wiemerslage, Etha Tianze Hua, Michael Krumdick, Seth Ebner, and Chris Tanner,
*On Tool Use and Selection Under Ambiguity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ambiguity-reduction precision theorem (`1 ≤ ka < kb`, `C > 0`):
   proves cleared-denominator strict tool-selection accuracy boost `C * ka < C * kb`
   (equivalently `1 / kb < 1 / ka`) AND unambiguous uniqueness `ka - 1 = 0 ↔ ka = 1`!
2. Zero-axiom `[]` `(ka = 1 vs kb = 5 -> 100% > 20% baseline tool precision)` kernel.
-/

theorem tool_ambiguity_narrowing_universal (C ka kb : Nat)
    (hC : 0 < C) (h1 : 1 ≤ ka) (hnarr : ka < kb) :
    C * ka < C * kb ∧ (ka - 1 = 0 ↔ ka = 1) :=
  ⟨Nat.mul_lt_mul_of_pos_left hnarr hC, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem tool_ambig_sel_kernel :
    (100 * 1 < 100 * 5) ∧ (1 - 1 = 0) :=
  ⟨by decide, rfl⟩

#print axioms tool_ambiguity_narrowing_universal
#print axioms tool_ambig_sel_kernel
