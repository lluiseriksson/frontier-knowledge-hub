/-!
# CPG Retail New-Product Launch Inventory Conservation Law (arXiv:2612.00936)
Original paper: Ankur Verma, Ankit Raj,
*New Product Forecasting in CPG & Retail*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal retail stock conservation proving whenever fulfilled demand `d` does not exceed available stock `s0 + r` (`d <= s0 + r`), ending inventory plus sales equals total supplied stock (`(s0 + r - d) + d = s0 + r`):
2. Zero-axiom `[]` `(200, 150, 275)` CPG-retail kernel.
-/

theorem cpg_inv_cons (s0 r d : Nat) (h : d ≤ s0 + r) :
    (s0 + r - d) + d = s0 + r := by
  omega

theorem cpg_inv_kernel : (200 + 150 - 275) + 275 = 350 ∧ 200 + 150 = 350 := by
  exact ⟨rfl, rfl⟩

#print axioms cpg_inv_cons
#print axioms cpg_inv_kernel
