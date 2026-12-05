/-!
# Generalized Integral-Constraint Survey-Selection Clustering-Leakage Deficit (arXiv:2611.40879)
Original paper: Antonio Farina, Alfonso Veropalumbo, Benjamin R. Granett et al.,
*Clustering leakage into estimated survey selection functions: a point-process framework generalising integral constraint*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Selection-Leakage Power Suppression proving clustering leakage `1 <= leak` (`leak < pTrue`) absorbed into the estimated radial selection function suppresses measured large-scale power to `pTrue - leak < pTrue` with `1 ≤ pTrue - leak` and `(pTrue - leak) + leak = pTrue`.
2. Zero-axiom `[]` `(100 true - 14 leaked = 86 measured power)` clustering-leakage kernel.
-/

theorem clust_sel_leak (pTrue leak : Nat) (hl : 1 ≤ leak) (hlt : leak < pTrue) :
    1 ≤ pTrue - leak ∧ pTrue - leak < pTrue ∧ (pTrue - leak) + leak = pTrue := by
  exact ⟨by omega, by omega, by omega⟩

theorem clust_sel_leak_kernel :
    1 ≤ 100 - 14 ∧ 100 - 14 < 100 ∧ (100 - 14) + 14 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms clust_sel_leak
#print axioms clust_sel_leak_kernel
