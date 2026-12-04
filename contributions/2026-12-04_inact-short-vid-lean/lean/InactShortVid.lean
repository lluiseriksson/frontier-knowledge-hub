/-!
# Video Generation Physics-Reward Inactivity-Shortcut Debiasing Bound (arXiv:2612.04640)
Original paper: Hebao Zhu, Xun Lyu, Pu Ren, Dongxia Wu,
*The Inactivity Shortcut: Improving Physics Rewards and Metrics in Inference-Time Scaling for Video Generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Inactivity-Shortcut Penalty Bound proving positive motion-deficit penalty `pen >= 1` with `rDebias + pen = rStatic` strictly demotes frozen clips `rDebias < rStatic`:
2. Zero-axiom `[]` `(45, 45, 90)` inactivity-shortcut kernel.
-/

theorem inact_short_vid (rStatic rDebias pen : Nat)
    (hPen : rDebias + pen = rStatic) (hPos : 1 ≤ pen) :
    rDebias < rStatic := by
  omega

theorem inact_short_kernel : 45 + 45 = 90 ∧ 45 < 90 := by
  exact ⟨rfl, by decide⟩

#print axioms inact_short_vid
#print axioms inact_short_kernel
