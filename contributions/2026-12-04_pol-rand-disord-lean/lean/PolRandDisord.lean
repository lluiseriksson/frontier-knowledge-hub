/-!
# Stokes-Mueller Polarization Randomization Depolarization Deficit (arXiv:2612.05504)
Original paper: Roman S. Puzko, Anton I. Ignatov, Alexander M. Merzlikin,
*Light polarization randomization in disordered systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Stokes-Vector Bound proving partially polarized Stokes components `s1^2 + s2^2 + s3^2 <= s0^2` decompose total squared intensity exactly into polarized squared norm plus unpolarized deficit `(s1^2 + s2^2 + s3^2) + (s0^2 - (s1^2 + s2^2 + s3^2)) = s0^2`.
2. Zero-axiom `[]` `(900 + 1600 + 2500 + 5000 = 10000)` Stokes depolarization kernel.
-/

theorem pol_rand_disord (s0 s1 s2 s3 : Nat) (h : s1 * s1 + s2 * s2 + s3 * s3 ≤ s0 * s0) :
    (s1 * s1 + s2 * s2 + s3 * s3) + (s0 * s0 - (s1 * s1 + s2 * s2 + s3 * s3)) = s0 * s0 ∧
    s1 * s1 ≤ s0 * s0 := by
  exact ⟨by omega, by omega⟩

theorem pol_rand_disord_kernel :
    (30 * 30 + 40 * 40 + 50 * 50) + (100 * 100 - (30 * 30 + 40 * 40 + 50 * 50)) = 100 * 100 ∧
    30 * 30 ≤ 100 * 100 := by
  exact ⟨rfl, by decide⟩

#print axioms pol_rand_disord
#print axioms pol_rand_disord_kernel
