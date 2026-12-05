/-!
# TRACE Ultrahigh-Temperature Alloy Composition Simplex Conservation (arXiv:2612.04440)
Original paper: Xinyu Yan, Mohan Liu, Kyosuke Yoshimi,
*TRACE: An Auditable LLM-Guided Composition Design System for Ultrahigh-Temperature Alloys*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Alloy-Substitution Simplex Invariant proving substituting `d <= c1` atomic per-mille of refractory element `1` with element `2` preserves exact total stoichiometry `(c1 - d) + (c2 + d) + c3 + c4 = c1 + c2 + c3 + c4`:
2. Zero-axiom `[]` `((400 - 30) + (250 + 30) + 200 + 150 = 1000)` TRACE-alloy kernel.
-/

theorem trace_uht_alloy (c1 c2 c3 c4 d : Nat) (hD : d ≤ c1) :
    (c1 - d) + (c2 + d) + c3 + c4 = c1 + c2 + c3 + c4 := by
  omega

theorem trace_uht_alloy_kernel :
    (400 - 30) + (250 + 30) + 200 + 150 = 1000 := by
  rfl

#print axioms trace_uht_alloy
#print axioms trace_uht_alloy_kernel
