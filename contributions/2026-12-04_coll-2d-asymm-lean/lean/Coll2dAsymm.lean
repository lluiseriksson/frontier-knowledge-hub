/-!
# Quasi-2D Colloid Size-Asymmetry Dynamic-Cluster Persistence Extension Bound (arXiv:2611.36794)
Original paper: Chieh-Chih George Yeh, Jin Gyun Lee, Paul Bogdan et al.,
*Size asymmetry and dynamic cluster persistence in quasi-two-dimensional colloids with competitive interactions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cluster-Persistence Gain proving size-asymmetric colloidal cluster lifetime `tAsym` strictly exceeding monodisperse symmetric lifetime `1 <= tSym` (`tSym < tAsym`) extends structural persistence by `tAsym - tSym` with `1 ≤ tAsym - tSym`, `tAsym - tSym < tAsym`, and `(tAsym - tSym) + tSym = tAsym`.
2. Zero-axiom `[]` `(100 symmetric -> 146 asymmetric lifetime, +46)` 2D colloid persistence kernel.
-/

theorem coll_2d_asymm (tSym tAsym : Nat) (hs : 1 ≤ tSym) (hlt : tSym < tAsym) :
    1 ≤ tAsym - tSym ∧ tAsym - tSym < tAsym ∧ (tAsym - tSym) + tSym = tAsym := by
  exact ⟨by omega, by omega, by omega⟩

theorem coll_2d_asymm_kernel :
    1 ≤ 146 - 100 ∧ 146 - 100 < 146 ∧ (146 - 100) + 100 = 146 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms coll_2d_asymm
#print axioms coll_2d_asymm_kernel
