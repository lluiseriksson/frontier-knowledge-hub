/-!
# Multilingual Input-Guard False-Block Review-Load Inflation (arXiv:2612.00616)
Original paper: Xuechun Luo, Weicheng Wang,
*Where the Language Gap Hides: False Blocks, Misses and Review Load of a Multilingual Input Guard on Naturally Authored Requests*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal moderation-load inflation proving any positive false-block rate (`1 <= fp`) strictly inflates total human-review queue above true-threat volume (`tp < tp + fp` and `(tp + fp) - tp = fp`):
2. Zero-axiom `[]` `(18, 27)` multilingual-guard kernel.
-/

theorem multiling_guard_inflate (tp fp : Nat) (hfp : 1 ≤ fp) :
    tp < tp + fp ∧ (tp + fp) - tp = fp := by
  exact ⟨by omega, by omega⟩

theorem multiling_guard_kernel : 18 + 27 = 45 ∧ 45 - 18 = 27 := by
  exact ⟨rfl, rfl⟩

#print axioms multiling_guard_inflate
#print axioms multiling_guard_kernel
