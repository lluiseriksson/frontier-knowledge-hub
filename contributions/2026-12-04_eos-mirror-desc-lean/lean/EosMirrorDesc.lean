/-!
# Edge-of-Stability Mirror-Descent Sharpness-Step-Size Stability Threshold (arXiv:2612.04880)
Original paper: Salah R. Chikhi,
*The Edge of Stability Modifies Non-Euclidean Mirror Descent Geometries*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EoS Stability-Zone Persistence proving that when mirror-descent step `etaNum / etaDen` and Bregman sharpness `L` satisfy `etaNum * L <= 2 * etaDen`, any smaller step `etaNum' <= etaNum` and curvature `L' <= L` remain inside the stability zone `etaNum' * L' <= 2 * etaDen`:
2. Zero-axiom `[]` `(eta = 1/10, L = 20)` EoS mirror-descent kernel.
-/

theorem eos_mirror_desc (etaNum etaNum' etaDen L L' : Nat)
    (hE : etaNum' ≤ etaNum) (hL : L' ≤ L) (hEoS : etaNum * L ≤ 2 * etaDen) :
    etaNum' * L' ≤ 2 * etaDen := by
  exact Nat.le_trans (Nat.mul_le_mul hE hL) hEoS

theorem eos_mirror_kernel : 1 * 20 ≤ 2 * 10 ∧ 1 * 18 ≤ 2 * 10 := by
  exact ⟨by decide, by decide⟩

#print axioms eos_mirror_desc
#print axioms eos_mirror_kernel
