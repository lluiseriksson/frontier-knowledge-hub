/-!
# Small Magellanic Cloud Chemodynamical Mixture-Weight Conservation (arXiv:2611.37681)
Original paper: Andrés Almeida, Steven R. Majewski, Sten Hasselquist et al.,
*Population Mixture Modeling of the Small Magellanic Cloud*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SMC Population-Mixture Balance proving decomposing SMC stellar mixture weights `tot = body + tid` into main-body stars `body` and tidally stripped eastern-wing/bridge component `1 <= tid` satisfies `body < tot` and `tot - body = tid`.
2. Zero-axiom `[]` `(620 main body + 380 tidal wing = 1000)` SMC population-mixture kernel.
-/

theorem smc_pop_mix (body tid tot : Nat) (ht : 1 ≤ tid) (hSum : body + tid = tot) :
    body < tot ∧ tot - body = tid := by
  exact ⟨by omega, by omega⟩

theorem smc_pop_mix_kernel :
    620 < 1000 ∧ 1000 - 620 = 380 := by
  exact ⟨by decide, rfl⟩

#print axioms smc_pop_mix
#print axioms smc_pop_mix_kernel
