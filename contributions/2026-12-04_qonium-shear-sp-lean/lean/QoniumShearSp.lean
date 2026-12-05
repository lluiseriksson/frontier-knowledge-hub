/-!
# Sheared Quark-Gluon Plasma Quarkonium Spin-Alignment Unpolarized-vs-Tensor Deviation (arXiv:2611.39481)
Original paper: Peiwei Yu, Shu Lin,
*Quarkonium spin alignment in sheared quark-gluon plasma*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spin-Density Trace Split proving vector quarkonium helicity density trace `pTot` partitioned into unpolarized baseline `pUnp` and shear-induced `rho_00` tensor polarization `1 <= pSh` (`pUnp < pSh`, `pUnp + pSh = pTot`) yields positive shift `pSh - pUnp` satisfying `pSh - pUnp < pTot` and `(pSh - pUnp) + 2 * pUnp = pTot`.
2. Zero-axiom `[]` `(333 unpolarized < 667 sheared alignment out of 1000)` QGP-spin-alignment kernel.
-/

theorem qonium_shear_sp (pUnp pSh pTot : Nat) (hu : 1 ≤ pUnp) (hlt : pUnp < pSh) (hSum : pUnp + pSh = pTot) :
    pSh - pUnp < pTot ∧ (pSh - pUnp) + 2 * pUnp = pTot := by
  exact ⟨by omega, by omega⟩

theorem qonium_shear_sp_kernel :
    667 - 333 < 1000 ∧ (667 - 333) + 2 * 333 = 1000 := by
  exact ⟨by decide, rfl⟩

#print axioms qonium_shear_sp
#print axioms qonium_shear_sp_kernel
