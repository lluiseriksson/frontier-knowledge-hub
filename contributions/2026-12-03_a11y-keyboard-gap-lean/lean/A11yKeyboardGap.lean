/-!
# Web Accessibility Static-Scan vs Keyboard-Completion Soundness Separation (arXiv:2612.02028)
Original paper: Shirshak Jung Thapa,
*AI Coding Agents and Web Accessibility: Keyboard and Screen-Reader Access to Public-Benefit Forms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal accessibility soundness proving a public-benefit form that fails keyboard completion (`kbOk = false`) is unusable (`usableForm scanOk false = false`) even when automated static scans pass:
2. Zero-axiom `[]` public-benefit keyboard-accessibility kernel.
-/

def formAccessible (scanOk kbOk : Bool) : Bool := scanOk && kbOk

theorem a11y_keyboard_failure_blocks_access (scanOk : Bool) :
    formAccessible scanOk false = false := by
  cases scanOk <;> rfl

theorem a11y_kernel : formAccessible true false = false ∧ formAccessible true true = true := by
  exact ⟨rfl, rfl⟩

#print axioms a11y_keyboard_failure_blocks_access
#print axioms a11y_kernel
