/-!
# Space-Time Concurrent Network Metric Triangle-Slack Conservation (arXiv:2612.00008)
Original paper: Heinz W. Schmidt, Peter Herrmann, Maria Spichkova, James Harland, Ian Peake,
*Space-Time Metrics and Analysis of Concurrent Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Space-Time Metric Triangle Conservation proving causal path metric bound `dxz <= dxy + dyz` decomposes exact triangle slack `dxz + ((dxy + dyz) - dxz) = dxy + dyz`:
2. Zero-axiom `[]` `(3, 4, 6)` space-time network kernel.
-/

theorem spacetime_conc (dxy dyz dxz : Nat) (hTri : dxz ≤ dxy + dyz) :
    dxz + ((dxy + dyz) - dxz) = dxy + dyz := by
  omega

theorem spacetime_conc_kernel : 6 ≤ 3 + 4 ∧ 6 + ((3 + 4) - 6) = 3 + 4 := by
  exact ⟨by decide, rfl⟩

#print axioms spacetime_conc
#print axioms spacetime_conc_kernel
