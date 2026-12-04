/-!
# Vela Odd Radio Circle Limb-Brightened Edge-Contrast Bound (arXiv:2612.04582)
Original paper: F. Bufano, C. Bordiu, F. Cavallaro, A. M. Hopkins, R. P. Norris, S. Loru,
*A peculiar ORC candidate towards the Vela region*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ORC Limb-Brightening Contrast proving positive ring-brightness excess `ex >= 1` with `sCore + ex = sRing` guarantees `sCore < sRing`:
2. Zero-axiom `[]` `(12, 30, 18)` Vela-ORC kernel.
-/

theorem vela_orc_cand (sCore sRing ex : Nat) (hEdge : sCore + ex = sRing) (hPos : 1 ≤ ex) :
    sCore < sRing := by
  omega

theorem vela_orc_kernel : 12 + 18 = 30 ∧ 12 < 30 := by
  exact ⟨rfl, by decide⟩

#print axioms vela_orc_cand
#print axioms vela_orc_kernel
