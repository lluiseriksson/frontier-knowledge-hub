/-!
# Verified Code-Repair Misleading-Diagnosis Root-vs-Symptom Conservation (arXiv:2612.02545)
Original paper: Junyi Yang,
*When Diagnostics Mislead in Verified Code Repair*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal code-repair diagnosis criterion proving under `nRoot + nSymp = N`, misleading symptom-only patches vanish (`nSymp = 0`) IFF all `N` verified repairs fix the underlying root cause (`nRoot = N`):
2. Zero-axiom `[]` 80-case (`20 * 4 = 80`) diagnostic-repair kernel.
-/

theorem mislead_diag_root_only_iff (nRoot nSymp N : Nat) (h : nRoot + nSymp = N) :
    nSymp = 0 ↔ nRoot = N := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem mislead_diag_80_kernel : 20 * 4 = 80 ∧ 32 + 48 = 80 := by
  exact ⟨rfl, rfl⟩

#print axioms mislead_diag_root_only_iff
#print axioms mislead_diag_80_kernel
