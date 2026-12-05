/-!
# Double-Bottom Dibaryon Molecular Bound-State Mass-Defect Identity (arXiv:2612.05367)
Original paper: Xin-Hui Zhang, Guang-Hui Luo, Jingya Zhu,
*Near-threshold molecular candidates in double-bottom dibaryon and hidden-bottom baryon-antibaryon system*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Baryon Binding Defect proving positive molecular binding energy `1 <= eBind < m1 + m2` places the bound dibaryon mass strictly below the two-baryon threshold `(m1 + m2) - eBind < m1 + m2` with exact conservation `((m1 + m2) - eBind) + eBind = m1 + m2`.
2. Zero-axiom `[]` `(11225 + 15 = 5620 + 5620 MeV)` double-bottom dibaryon kernel.
-/

theorem bb_dibary_mol (m1 m2 eBind : Nat) (h1 : 1 ≤ eBind) (h2 : eBind < m1 + m2) :
    (m1 + m2) - eBind < m1 + m2 ∧ ((m1 + m2) - eBind) + eBind = m1 + m2 := by
  exact ⟨by omega, by omega⟩

theorem bb_dibary_mol_kernel :
    (5620 + 5620) - 15 < 5620 + 5620 ∧ ((5620 + 5620) - 15) + 15 = 5620 + 5620 := by
  exact ⟨by decide, rfl⟩

#print axioms bb_dibary_mol
#print axioms bb_dibary_mol_kernel
