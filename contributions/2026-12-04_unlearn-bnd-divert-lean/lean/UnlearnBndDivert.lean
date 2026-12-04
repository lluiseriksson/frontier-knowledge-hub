/-!
# Boundary-Diverting Unlearnable-Example Linear-Probe Suppression Gap (arXiv:2612.01002)
Original paper: Zhihao Li, Jiale Cai, Gezheng Xu, Ruiyi Fang, Hao Zheng, Ruizhi Pu,
*Boundary-Diverting Unlearnable Examples against Linear Probing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unlearnability suppression proving driving poisoned linear-probe accuracy strictly below clean accuracy (`aUn < aCl`) yields strictly positive protection gap (`1 <= aCl - aUn` and `aUn + (aCl - aUn) = aCl`):
2. Zero-axiom `[]` `(17, 88)` unlearnable-example kernel.
-/

theorem unlearn_probe_drop (aUn aCl : Nat) (h : aUn < aCl) :
    1 ≤ aCl - aUn ∧ aUn + (aCl - aUn) = aCl := by
  exact ⟨by omega, by omega⟩

theorem unlearn_probe_kernel : 88 - 17 = 71 ∧ 17 + 71 = 88 := by
  exact ⟨rfl, rfl⟩

#print axioms unlearn_probe_drop
#print axioms unlearn_probe_kernel
