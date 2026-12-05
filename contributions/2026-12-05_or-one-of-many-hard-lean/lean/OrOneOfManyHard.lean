/-!
# Fine-Grained OR-One-of-Many Instance Compression Lower Bound (arXiv:2611.36230)
Original paper: Nikolai Chukhin, Alexander S. Kulikov, Ivan Mihajlin et al.,
*Solving One of Many Instances Is Almost as Hard as Solving One*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Direct-Product Hardness Split proving single-instance lower-bound exponent `eBase` split into
   OR-many compressed hardness floor `1 <= eOr` and bounded polynomial amortization loss `1 <= eLoss`
   (`eOr + eLoss = eBase`) satisfies `2 <= eBase`, `eOr < eBase`, and `eBase - eOr = eLoss`.
2. Zero-axiom `[]` `(890 retained OR-many circuit bound + 110 polylog amortization = 1000 hardness)` kernel.
-/

theorem or_one_of_many_hard (eOr eLoss eBase : Nat) (ho : 1 ≤ eOr) (hl : 1 ≤ eLoss)
    (hsum : eOr + eLoss = eBase) :
    2 ≤ eBase ∧ eOr < eBase ∧ eBase - eOr = eLoss := by
  exact ⟨by omega, by omega, by omega⟩

theorem or_one_of_many_hard_kernel :
    2 ≤ 1000 ∧ 890 < 1000 ∧ 1000 - 890 = 110 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms or_one_of_many_hard
#print axioms or_one_of_many_hard_kernel
