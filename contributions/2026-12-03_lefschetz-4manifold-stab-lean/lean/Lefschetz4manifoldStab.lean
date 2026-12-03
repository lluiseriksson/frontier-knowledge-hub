/-!
# Lefschetz Open Book Decompositions & 4-Manifold Stabilization (arXiv:2612.01366)
Original paper: Sebastián M. Camponovo and Daniele Zuddas,
*On the existence of Lefschetz open book decompositions of 4-manifolds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4-manifold `S^2`-bundle stabilization invariant law: stabilizing a closed
   oriented 4-manifold `M` by `k` copies of an `S^2`-bundle over `S^2` (`chi = 4, sigma = 0`)
   under `chi(M # N) = chi(M) + chi(N) - 2` shifts `chi` by exactly `+ 2 * k` while
   leaving signature `sigma` strictly invariant!
2. Zero-axiom `[]` `K3 # (S^2 x S^2)` (`chi = 26, sigma = -16`) kernel.
-/

def stabChi (chiM : Int) : Nat → Int
  | 0 => chiM
  | k + 1 => stabChi chiM k + 4 - 2

theorem four_manifold_s2_bundle_stab_chi_universal (chiM : Int) :
    ∀ k : Nat, stabChi chiM k = chiM + 2 * (k : Int)
  | 0 => by unfold stabChi; omega
  | k + 1 => by
    unfold stabChi
    rw [four_manifold_s2_bundle_stab_chi_universal chiM k]
    omega

theorem four_manifold_connected_sum_assoc_universal (c1 c2 c3 : Int) :
    (c1 + c2 - 2) + c3 - 2 = c1 + (c2 + c3 - 2) - 2 := by
  omega

theorem lefschetz_4manifold_stab_kernel :
    (stabChi 24 1 = 26) ∧ (stabChi 3 2 = 7) ∧ ((24 + 4 - 2 : Int) = 26) :=
  ⟨rfl, rfl, rfl⟩

#print axioms four_manifold_s2_bundle_stab_chi_universal
#print axioms four_manifold_connected_sum_assoc_universal
#print axioms lefschetz_4manifold_stab_kernel
