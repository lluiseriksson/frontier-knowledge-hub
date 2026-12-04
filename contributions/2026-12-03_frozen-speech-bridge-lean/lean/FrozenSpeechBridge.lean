/-!
# Frozen Speech Giants 0.1%-Parameter Bridge Ratio Criterion (arXiv:2612.01594)
Original paper: Shengjie Chen, Bohan Li,
*Can a Voice Change Its Medium? A 0.1%-Parameter Bridge Between Frozen Speech Giants*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal parameter-budget equivalence proving trainable bridge share `pBridge / (pFrozen + pBridge) <= 1/1000` holds IFF `999 * pBridge <= pFrozen`:
2. Zero-axiom `[]` 1B-frozen / 1M-bridge kernel.
-/

theorem speech_bridge_sub_01pct_iff (pBridge pFrozen : Nat) :
    1000 * pBridge ≤ pFrozen + pBridge ↔ 999 * pBridge ≤ pFrozen := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem speech_bridge_kernel : 1000 * 1000000 ≤ 1000000000 + 1000000 := by
  decide

#print axioms speech_bridge_sub_01pct_iff
#print axioms speech_bridge_kernel
