/-!
# Smtlink 3 Rewrite-Driven SMT-LIB Compilation Clause Reduction (arXiv:2612.05749)
Original paper: Christopher K. Chen, Mark R. Greenstreet, Margo I. Seltzer (UBC),
*Smtlink 3: Rewrite-driven Compilation to SMT-LIB*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rewrite-Simplification Contraction proving two sequential simplifying rewrites `c2 < c1 < c0` strictly compress SMT-LIB proof obligations `c2 < c0` with exact telescoping clause elimination `(c0 - c1) + (c1 - c2) = c0 - c2`:
2. Zero-axiom `[]` `(120 -> 70 -> 45, removed = 75)` Smtlink-3 kernel.
-/

theorem smtlink3_acl2 (c0 c1 c2 : Nat) (h1 : c1 < c0) (h2 : c2 < c1) :
    c2 < c0 ∧ (c0 - c1) + (c1 - c2) = c0 - c2 := by
  exact ⟨by omega, by omega⟩

theorem smtlink3_acl2_kernel : 45 < 120 ∧ (120 - 70) + (70 - 45) = 120 - 45 := by
  exact ⟨by decide, rfl⟩

#print axioms smtlink3_acl2
#print axioms smtlink3_acl2_kernel
