/-!
# Th-229 Hyperfine Angular-Momentum Coupling Span Identity (arXiv:2612.05545)
Original paper: Yan Zhang, Dongni Chen, Wu Wang, Shan-Gui Zhou,
*Crucial Role of Hyperfine Resolution in Electronic Bridge Excitation of the $^{229}$Th Nucleus*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hyperfine Multiplet Span proving doubled nuclear spin `i2` and electronic angular momentum `j2` span `Int.natAbs ((i2 : Int) - (j2 : Int)) <= i2 + j2` with exact triangle-rule width `(i2 + j2) - Int.natAbs ((i2 : Int) - (j2 : Int)) = 2 * min i2 j2`.
2. Zero-axiom `[]` `((5 + 3) - |5 - 3| = 2 * 3 = 6)` Th-229 hyperfine kernel.
-/

theorem th229_hyperf_eb (i2 j2 : Nat) :
    Int.natAbs ((i2 : Int) - (j2 : Int)) ≤ i2 + j2 ∧
    (i2 + j2) - Int.natAbs ((i2 : Int) - (j2 : Int)) = 2 * min i2 j2 := by
  exact ⟨by omega, by omega⟩

theorem th229_hyperf_eb_kernel :
    Int.natAbs ((5 : Int) - (3 : Int)) ≤ 5 + 3 ∧
    (5 + 3) - Int.natAbs ((5 : Int) - (3 : Int)) = 2 * min 5 3 := by
  exact ⟨by decide, rfl⟩

#print axioms th229_hyperf_eb
#print axioms th229_hyperf_eb_kernel
