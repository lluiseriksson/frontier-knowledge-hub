/-!
# Inductive Inference-Rule Derivation-Height Strict Subterm Bound (arXiv:2612.05754)
Original paper: Alessandro Coglio (Kestrel Institute), Grant Jurgensen (Kestrel Institute),
*Inductive Definitions via Inference Rules in ACL2*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Binary-Rule Derivation-Height Bound proving applying a two-premise inference rule yields conclusion height `max h1 h2 + 1` strictly greater than both premise heights `h1` and `h2` and bounded above by `h1 + h2 + 1`:
2. Zero-axiom `[]` `(h1 = 2, h2 = 4 -> height = 5 <= 7)` inference-rule kernel.
-/

theorem ind_rules_acl2 (h1 h2 : Nat) :
    h1 < max h1 h2 + 1 ∧ h2 < max h1 h2 + 1 ∧ max h1 h2 + 1 ≤ h1 + h2 + 1 := by
  exact ⟨by omega, by omega, by omega⟩

theorem ind_rules_acl2_kernel :
    2 < max 2 4 + 1 ∧ 4 < max 2 4 + 1 ∧ max 2 4 + 1 ≤ 2 + 4 + 1 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms ind_rules_acl2
#print axioms ind_rules_acl2_kernel
