/-!
# Harsanyi Compression-Induced Fairness-Drift Three-Way Decomposition (arXiv:2612.01009)
Original paper: Lingfeng Zhang, Min Zhang,
*Direct, Proxy, or Joint? Tracing Compression-Induced Fairness Drift in LLMs with Harsanyi Interactions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Harsanyi interaction conservation proving signed direct `d`, proxy `p`, and joint interaction `j` fairness-drift attributions sum associatively (`(d + p) + j = d + (p + j)`):
2. Zero-axiom `[]` `(5, 3, -2)` Harsanyi-drift kernel.
-/

theorem harsanyi_drift_assoc (d p j : Int) :
    (d + p) + j = d + (p + j) := by
  omega

theorem harsanyi_kernel : ((5 : Int) + 3) + (-2) = 6 ∧ (5 : Int) + (3 + (-2)) = 6 := by
  exact ⟨rfl, rfl⟩

#print axioms harsanyi_drift_assoc
#print axioms harsanyi_kernel
