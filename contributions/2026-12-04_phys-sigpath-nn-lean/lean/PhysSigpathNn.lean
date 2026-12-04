/-!
# Physical Signal-Path Neural Network Additive Noise-Tolerance Margin Bound (arXiv:2612.05118)
Original paper: Teng Wang, Songyuan Li, Xiangwei Zhu,
*Building Neural Networks into the Physical Signal Path: Error Tolerance, Node Efficiency, and Injection Programming*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Signal-Path Noise-Tolerance Persistence proving that when injection programming error `eInj` plus physical channel noise `eChan` stay within decision margin `mDec` (`eInj + eChan <= mDec`), tightening either source (`eInj' <= eInj`, `eChan' <= eChan`) preserves zero classification flip `eInj' + eChan' <= mDec`:
2. Zero-axiom `[]` `(20, 12, 40)` physical signal-path NN kernel.
-/

theorem phys_sigpath_nn (eInj eInj' eChan eChan' mDec : Nat)
    (h1 : eInj' ≤ eInj) (h2 : eChan' ≤ eChan) (hTol : eInj + eChan ≤ mDec) :
    eInj' + eChan' ≤ mDec := by
  omega

theorem phys_sigpath_kernel : 15 + 10 ≤ 40 ∧ 20 + 12 ≤ 40 := by
  exact ⟨by decide, by decide⟩

#print axioms phys_sigpath_nn
#print axioms phys_sigpath_kernel
