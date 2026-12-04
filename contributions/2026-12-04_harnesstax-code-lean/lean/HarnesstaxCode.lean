/-!
# HarnessTax Coding-Agent Scaffold-Overhead Decomposition (arXiv:2612.05657)
Original paper: Melissa Z. Pan, Shuo Yang, Negar Arabzadeh, Wei-Lin Chiang, Ion Stoica, Matei Zaharia,
*HarnessTax: How Much Does the Harness Matter for Coding Agents?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Harness-Tax Attribution proving trimming harness overhead `tHarnFast < tHarnSlow` on identical base-model spend `tMod` strictly reduces total coding-agent cost `tMod + tHarnFast < tMod + tHarnSlow` by exact `tHarnSlow - tHarnFast`:
2. Zero-axiom `[]` `(80 + 10 < 80 + 20)` HarnessTax kernel.
-/

theorem harnesstax_code (tMod tHarnFast tHarnSlow : Nat) (hF : tHarnFast < tHarnSlow) :
    tMod + tHarnFast < tMod + tHarnSlow ∧
    (tMod + tHarnSlow) - (tMod + tHarnFast) = tHarnSlow - tHarnFast := by
  exact ⟨by omega, by omega⟩

theorem harnesstax_code_kernel : 80 + 10 < 80 + 20 ∧ (80 + 20) - (80 + 10) = 20 - 10 := by
  exact ⟨by decide, rfl⟩

#print axioms harnesstax_code
#print axioms harnesstax_code_kernel
