/-!
# Good Papers Scholarly Utility Ranking Strict-Transitivity Bound (arXiv:2612.04552)
Original paper: Zhenyu Lei, Shangbin Feng, Zhaoxuan Tan, Binchi Zhang, Zihan Chen, Jundong Li,
*Good Papers: Telling Which Research Papers Are Worth Reading*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Three-Tier Paper-Ranking Separation proving `sLow < sMid` and `sMid < sTop` enforce `sLow + 2 <= sTop`:
2. Zero-axiom `[]` `(48, 72, 95)` Good-Papers kernel.
-/

theorem good_pap_rank (sLow sMid sTop : Nat) (h1 : sLow < sMid) (h2 : sMid < sTop) :
    sLow + 2 ≤ sTop := by
  omega

theorem good_pap_kernel : 48 < 72 ∧ 72 < 95 ∧ 48 + 2 ≤ 95 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms good_pap_rank
#print axioms good_pap_kernel
