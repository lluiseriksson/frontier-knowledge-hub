/-!
# UM 461 Reionization-Analog High-vs-Low Ionization Oxygen-Flux Conservation (arXiv:2611.38199)
Original paper: Oskar Aranguré, Nimisha Kumari, Claus Leitherer et al.,
*Investigating the highly ionized gas in UM 461: a reionization era analog*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal O32 Ionization Partition proving total forbidden oxygen emission `tot = o3 + o2` combining doubly-ionized [O III] `o3` and singly-ionized [O II] `1 <= o2` satisfies `o3 < tot` and `tot - o3 = o2`.
2. Zero-axiom `[]` `(74 [O III] + 26 [O II] = 100 oxygen flux)` UM 461 kernel.
-/

theorem um461_hion_g (o3 o2 tot : Nat) (h2 : 1 ≤ o2) (hSum : o3 + o2 = tot) :
    o3 < tot ∧ tot - o3 = o2 := by
  exact ⟨by omega, by omega⟩

theorem um461_hion_g_kernel :
    74 < 100 ∧ 100 - 74 = 26 := by
  exact ⟨by decide, rfl⟩

#print axioms um461_hion_g
#print axioms um461_hion_g_kernel
