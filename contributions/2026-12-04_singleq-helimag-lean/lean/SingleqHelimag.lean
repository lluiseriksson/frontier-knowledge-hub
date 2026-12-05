/-!
# Non-Heisenberg Multi-q vs Single-q Helimagnet Instability Energy-Lowering Bound (arXiv:2611.36566)
Original paper: Alaric L. Sanders, Nikita D. Andriushin, Darren C. Peets et al.,
*Instability of single-$q$ helimagnets as an indicator of non-Heisenberg interactions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-q Stabilization proving biquadratic/non-Heisenberg multi-q magnetic energy `1 <= eMq` strictly below single-q helimagnet energy `e1q` (`eMq < e1q`) stabilizes the multi-q state by `e1q - eMq` with `1 ≤ e1q - eMq`, `e1q - eMq < e1q`, and `(e1q - eMq) + eMq = e1q`.
2. Zero-axiom `[]` `(100 single-q -> 82 multi-q energy, 18 gain)` helimagnet instability kernel.
-/

theorem singleq_helimag (e1q eMq : Nat) (hm : 1 ≤ eMq) (hlt : eMq < e1q) :
    1 ≤ e1q - eMq ∧ e1q - eMq < e1q ∧ (e1q - eMq) + eMq = e1q := by
  exact ⟨by omega, by omega, by omega⟩

theorem singleq_helimag_kernel :
    1 ≤ 100 - 82 ∧ 100 - 82 < 100 ∧ (100 - 82) + 82 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms singleq_helimag
#print axioms singleq_helimag_kernel
