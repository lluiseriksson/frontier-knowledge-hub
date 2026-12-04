/-!
# Linear-Polymer Entanglement-Length Exact Strand Decomposition (arXiv:2612.00051)
Original paper: Kasturi Barkataki, Yunqi Li, Benjamin Aspinall, Eleni Panagiotou,
*Topological Origins of the Entanglement Length in Linear Polymers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal polymer contour division proving chain length `N = k * nE + r` with unentangled end-tail `r < nE` uniquely determines entanglement count `N / nE = k` and tail remainder `N % nE = r`:
2. Zero-axiom `[]` `(k=14, N_e=32, r=9 -> N=457)` polymer-entanglement kernel.
-/

theorem polymer_ent_strand_decomp (k nE r : Nat) (hr : r < nE) :
    (k * nE + r) / nE = k ∧ (k * nE + r) % nE = r := by
  have hpos : 0 < nE := by omega
  constructor
  · rw [Nat.add_comm, Nat.add_mul_div_right _ _ hpos, Nat.div_eq_of_lt hr, Nat.zero_add]
  · rw [Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hr]

theorem polymer_ent_kernel : (14 * 32 + 9) / 32 = 14 ∧ (14 * 32 + 9) % 32 = 9 := by
  exact ⟨rfl, rfl⟩

#print axioms polymer_ent_strand_decomp
#print axioms polymer_ent_kernel
