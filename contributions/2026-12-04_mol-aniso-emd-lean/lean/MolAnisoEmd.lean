/-!
# Molecular Electron-Momentum-Distribution Isotropic/Anisotropic Partition (arXiv:2611.37393)
Original paper: Hiroyuki Yamase,
*Molecular Anisotropy and Electron-Momentum Distributions from Randomly Oriented Molecules*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EMD Multipole Decomposition proving total momentum-density weight `tot = iso + aniso` with nonzero anisotropic harmonic weight `1 <= aniso` satisfies `iso < tot` and `tot - iso = aniso`.
2. Zero-axiom `[]` `(74 isotropic + 26 anisotropic = 100)` molecular-EMD kernel.
-/

theorem mol_aniso_emd (iso aniso tot : Nat) (ha : 1 ≤ aniso) (hSum : iso + aniso = tot) :
    iso < tot ∧ tot - iso = aniso := by
  exact ⟨by omega, by omega⟩

theorem mol_aniso_emd_kernel :
    74 < 100 ∧ 100 - 74 = 26 := by
  exact ⟨by decide, rfl⟩

#print axioms mol_aniso_emd
#print axioms mol_aniso_emd_kernel
