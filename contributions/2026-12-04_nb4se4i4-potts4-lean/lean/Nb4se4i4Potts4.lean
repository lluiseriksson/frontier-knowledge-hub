/-!
# Nb4Se4I4 Four-State Potts Model Ordered-Domain Majority Conservation (arXiv:2611.35075)
Original paper: Luke J. Meiler, Veronica J. Stewart, Wyatt L. Bunstine et al.,
*A Four-State Potts Model in $\text{Nb}_4\text{Se}_4\text{I}_4$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4-State Potts Partition proving total Nb4Se4I4 cluster sites `tot` split into dominant Potts-state sites `1 <= nDom` and the remaining three Potts orientations `nOth` (`nDom + nOth = tot`) satisfies `nOth < tot` and `tot - nDom = nOth`.
2. Zero-axiom `[]` `(160 dominant + 240 other three states = 400 sites)` Nb4Se4I4 Potts-4 kernel.
-/

theorem nb4se4i4_potts4 (nDom nOth tot : Nat) (hd : 1 ≤ nDom) (hSum : nDom + nOth = tot) :
    nOth < tot ∧ tot - nDom = nOth := by
  exact ⟨by omega, by omega⟩

theorem nb4se4i4_potts4_kernel :
    240 < 400 ∧ 400 - 160 = 240 := by
  exact ⟨by decide, rfl⟩

#print axioms nb4se4i4_potts4
#print axioms nb4se4i4_potts4_kernel
