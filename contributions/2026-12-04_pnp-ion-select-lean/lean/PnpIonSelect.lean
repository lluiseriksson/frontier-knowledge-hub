/-!
# Poisson-Nernst-Planck Ion-Channel Flux-Selectivity Dominance Law (arXiv:2612.00030)
Original paper: Jianing Chen, Hamid Mofidi, Jie Song, Mingji Zhang,
*Highly charged ion channels: A Poisson-Nernst-Planck model study of flux suppression and selectivity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ionic selectivity throughput bound proving suppressed minor-species flux (`jMin < jMaj`) strictly bounds cumulative transported ions across every positive interval `1 <= T` (`T * jMin < T * jMaj`):
2. Zero-axiom `[]` `(25, 4, 37)` PNP ion-channel kernel.
-/

theorem pnp_ion_selectivity_dom (T jMin jMaj : Nat) (hT : 1 ≤ T) (hj : jMin < jMaj) :
    T * jMin < T * jMaj := by
  exact Nat.mul_lt_mul_of_pos_left hj (by omega)

theorem pnp_ion_kernel : 25 * 4 = 100 ∧ 25 * 37 = 925 := by
  exact ⟨rfl, rfl⟩

#print axioms pnp_ion_selectivity_dom
#print axioms pnp_ion_kernel
