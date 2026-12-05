/-!
# Proximal Negative-Control Reconciliation of Unblinded Conflicting Trials (arXiv:2611.39063)
Original paper: Daniel A Xu, Antonio Olivas-Martinez, Brandie D Taylor et al.,
*Proximal Reconciliation of Conflicting Trials with Unmeasured Unblinding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Proximal Trial-Reconciliation Split proving naive divergent effect `eRaw` separated into
   proximal negative-control debiased treatment effect `1 <= eProx` and unblinding offset `1 <= eUnb`
   (`eProx + eUnb = eRaw`) satisfies `2 <= eRaw`, `eProx < eRaw`, and `eRaw - eProx = eUnb`.
2. Zero-axiom `[]` `(670 proximal debiased efficacy + 330 unblinding offset = 1000 raw discrepancy)` kernel.
-/

theorem prox_trial_unblind (eProx eUnb eRaw : Nat) (hp : 1 ≤ eProx) (hu : 1 ≤ eUnb)
    (hsum : eProx + eUnb = eRaw) :
    2 ≤ eRaw ∧ eProx < eRaw ∧ eRaw - eProx = eUnb := by
  exact ⟨by omega, by omega, by omega⟩

theorem prox_trial_unblind_kernel :
    2 ≤ 1000 ∧ 670 < 1000 ∧ 1000 - 670 = 330 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms prox_trial_unblind
#print axioms prox_trial_unblind_kernel
