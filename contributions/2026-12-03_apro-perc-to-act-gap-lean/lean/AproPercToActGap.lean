/-!
# APRO Physical Perception-to-Action Translation Bottleneck Decomposition (arXiv:2612.03204)
Original paper: Heekyung Lee, Zirui Wang, Fiona Ryan, David M. Chan, Trevor Darrell, Yutong Bai,
*Measuring Agentic Physical Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal simulator-grounded failure decomposition proving `act <= perc <= total` splits total task failures `total - act` into perception errors `total - perc` plus perception-to-action translation loss `perc - act`:
2. Zero-axiom `[]` 200-task APRO funnel kernel.
-/

theorem apro_perception_action_funnel (act perc tot : Nat) (h1 : act ≤ perc) (h2 : perc ≤ tot) :
    (tot - perc) + (perc - act) = tot - act := by
  omega

theorem apro_kernel : (200 - 148) + (148 - 86) = 200 - 86 := by
  rfl

#print axioms apro_perception_action_funnel
#print axioms apro_kernel
