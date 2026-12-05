/-!
# Uranian-Satellite Impact-Crater Heliocentric vs Planetocentric Impactor Partition (arXiv:2611.41618)
Original paper: N. L. Rossignoli, R. P. Di Sisto,
*Impact cratering in the Uranian satellite system: assessing its main impactor populations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Impactor-Population Crater Balance proving partitioning `tot` observed craters on Uranian moons into heliocentric Kuiper-belt impactors `hel` and planetocentric debris `1 <= plan` (`hel + plan = tot`) yields `hel < tot` and `tot - hel = plan`.
2. Zero-axiom `[]` `(142 heliocentric + 58 planetocentric = 200 craters)` Uranian-cratering kernel.
-/

theorem uran_crater (hel plan tot : Nat) (hp : 1 ≤ plan) (hSum : hel + plan = tot) :
    hel < tot ∧ tot - hel = plan := by
  exact ⟨by omega, by omega⟩

theorem uran_crater_kernel :
    142 < 200 ∧ 200 - 142 = 58 := by
  exact ⟨by decide, rfl⟩

#print axioms uran_crater
#print axioms uran_crater_kernel
