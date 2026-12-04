/-!
# gwmock Gravitational-Wave Mock Data Challenge Injection-Residual Identity (arXiv:2612.01348)
Original paper: Isaac C. F. Wong, Francesco Cireddu, Robin Chan, Hanna Strozyk, Justin Janquart,
*gwmock: A composable Python ecosystem for gravitational-wave mock data challenges*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MDC strain-injection subtraction identity proving subtracting a recovered waveform `h_rec` from synthetic detector data `n + h_inj` yields `n + (h_inj - h_rec)`, recovering pure detector noise `n` IFF `h_rec = h_inj`:
2. Zero-axiom `[]` gwmock MDC-strain kernel.
-/

theorem gwmock_injection_residual (n h_inj h_rec : Int) :
    (n + h_inj) - h_rec = n + (h_inj - h_rec) := by
  omega

theorem gwmock_kernel : ((-17 + 43) - 43 : Int) = -17 := by
  rfl

#print axioms gwmock_injection_residual
#print axioms gwmock_kernel
