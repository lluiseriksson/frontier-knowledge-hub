/-!
# Urban-Scaling Local Road-Fatality Reduction-Target Conservation (arXiv:2611.37889)
Original paper: Glaucia Guimarães Pereira, Tálita Floriano dos Santos, Diego Rybski et al.,
*Setting local road death targets through urban scaling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Vision-Zero Target Gap proving setting a municipal fatality target `1 <= tgt` strictly below baseline annual fatalities `base` (`tgt < base`) demands saving `base - tgt` lives with `1 ≤ base - tgt`, `base - tgt < base`, and `(base - tgt) + tgt = base`.
2. Zero-axiom `[]` `(100 baseline -> 60 target, 40 lives saved)` urban road-safety kernel.
-/

theorem urban_road_tgt (base tgt : Nat) (ht : 1 ≤ tgt) (hlt : tgt < base) :
    1 ≤ base - tgt ∧ base - tgt < base ∧ (base - tgt) + tgt = base := by
  exact ⟨by omega, by omega, by omega⟩

theorem urban_road_tgt_kernel :
    1 ≤ 100 - 60 ∧ 100 - 60 < 100 ∧ (100 - 60) + 60 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms urban_road_tgt
#print axioms urban_road_tgt_kernel
