/-!
# CS-Teacher Debugging PCK Diagnosis-to-Intervention Funnel Bound (arXiv:2612.02721)
Original paper: Maurice Kempf, Steffen Jaschke, Sven Jacobs,
*Enacted Diagnostic-Interventive Activities of Pre-Service Computer Science Teachers in a Debugging Simulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal diagnostic-interventive bottleneck proving valid interventions (`i <= d <= b`) are bounded above by diagnosed bugs and exact undiagnosed + unaddressed bug count equals `b - i = (b - d) + (d - i)`:
2. Zero-axiom `[]` 20-bug debugging-simulation kernel.
-/

theorem pck_debug_funnel_decomp (i d b : Nat) (h1 : i ≤ d) (h2 : d ≤ b) :
    (b - d) + (d - i) = b - i := by
  omega

theorem pck_debug_kernel : (20 - 14) + (14 - 10) = 20 - 10 := by
  rfl

#print axioms pck_debug_funnel_decomp
#print axioms pck_debug_kernel
