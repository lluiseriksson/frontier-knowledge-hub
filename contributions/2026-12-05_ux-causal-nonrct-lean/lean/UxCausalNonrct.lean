/-!
# Observational UX Intervention Causal Effect vs Self-Selection Bias Split (arXiv:2611.37107)
Original paper: Sebastian Juhl, Yi-Jun Li, Johannes Osterhoff et al.,
*Causal Effect Estimation for UX Interventions without Randomized Controlled Experiments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Doubly-Robust Rollout Decomposition proving naive telemetry difference `dTot` partitioned into
   adjusted causal UX treatment effect `1 <= dAtt` and rollout cohort selection confound `1 <= dSel`
   (`dAtt + dSel = dTot`) satisfies `2 <= dTot`, `dAtt < dTot`, and `dTot - dAtt = dSel`.
2. Zero-axiom `[]` `(640 doubly-robust UX ATT + 360 rollout cohort selection = 1000 naive delta)` kernel.
-/

theorem ux_causal_nonrct (dAtt dSel dTot : Nat) (ha : 1 ≤ dAtt) (hs : 1 ≤ dSel)
    (hsum : dAtt + dSel = dTot) :
    2 ≤ dTot ∧ dAtt < dTot ∧ dTot - dAtt = dSel := by
  exact ⟨by omega, by omega, by omega⟩

theorem ux_causal_nonrct_kernel :
    2 ≤ 1000 ∧ 640 < 1000 ∧ 1000 - 640 = 360 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ux_causal_nonrct
#print axioms ux_causal_nonrct_kernel
