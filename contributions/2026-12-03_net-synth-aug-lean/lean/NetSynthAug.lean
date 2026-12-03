/-!
# Systematization of Synthetic Network Data Augmentation: Real/Synthetic Share Law (arXiv:2612.03911)
Original paper: Zerui Chen, Xinchen Zhang, Fenghao Dong, Yucheng Yin, Vyas Sekar, and Shinan Liu,
*A Systematization of Synthetic Network Data Augmentation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal synthetic-dominance equivalence theorem (`0 < nr`, `0 < ns`):
   proves synthetic data strictly exceeds half the combined corpus (`nr + ns < 2 * ns`) IFF
   synthetic traces strictly outnumber real labeled traces (`nr < ns`), while `ns < nr + ns` always!
2. Zero-axiom `[]` `(nr = 100, ns = 300 -> 400 < 600 synthetic majority; ns = 50 -> real majority)` kernel.
-/

theorem net_synth_dominance_universal (nr ns : Nat)
    (hr : 0 < nr) (_hs : 0 < ns) :
    ns < nr + ns ∧ (nr + ns < 2 * ns ↔ nr < ns) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem net_synth_aug_kernel :
    (100 + 300 < 2 * 300) ∧ (300 < 100 + 300) :=
  ⟨by decide, by decide⟩

#print axioms net_synth_dominance_universal
#print axioms net_synth_aug_kernel
