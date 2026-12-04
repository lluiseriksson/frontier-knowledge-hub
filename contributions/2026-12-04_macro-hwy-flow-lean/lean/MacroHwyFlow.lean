/-!
# Macroscopic Highway Cell-Transmission-Model Two-Cell Vehicle Conservation (arXiv:2612.05510)
Original paper: Julius Schlapbach, Michail A. Makridis, Anastasios Kouvelas,
*Unified Open-Source Framework for Macroscopic Traffic Flow Modelling on Highway Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Cell Highway Conservation proving transferring `f12` vehicles from upstream cell `n1` to downstream cell `n2` with external inflow `qIn` and exit `qOut` (`n1' + f12 = n1 + qIn`, `n2' + qOut = n2 + f12`) conserves total corridor vehicles `n1' + n2' + qOut = n1 + n2 + qIn`:
2. Zero-axiom `[]` `(n1 = 50, n2 = 40, qIn = 20, f12 = 15, qOut = 10)` CTM highway kernel.
-/

theorem macro_hwy_flow (n1 n2 n1' n2' qIn f12 qOut : Nat)
    (h1 : n1' + f12 = n1 + qIn) (h2 : n2' + qOut = n2 + f12) :
    n1' + n2' + qOut = n1 + n2 + qIn := by
  omega

theorem macro_hwy_kernel : 55 + 45 + 10 = 50 + 40 + 20 := by
  rfl

#print axioms macro_hwy_flow
#print axioms macro_hwy_kernel
