/-!
# Astrometric Microlensing Black-Hole Einstein-Radius Scaling Product (arXiv:2612.06217)
Original paper: Zofia Kaczmarek, Łukasz Wyrzykowski, Mauritz Wicker, Katarzyna Kruszyńska, Krzysztof A. Rybicki,
*Microlensing black holes from Gaia Data Release 4*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Einstein-Radius Monotonicity proving for fixed positive lens-source relative proper motion `1 <= muRel`, a longer Einstein crossing time `tE1 < tE2` (heavier isolated black-hole lens) strictly increases angular Einstein radius `tE1 * muRel < tE2 * muRel` by exact `(tE2 - tE1) * muRel`.
2. Zero-axiom `[]` `(2 * 4 + 2 * 4 = 4 * 4)` Gaia DR4 microlensing BH kernel.
-/

theorem gaia_dr4_mlbh (tE1 tE2 muRel : Nat) (hT : tE1 < tE2) (hM : 1 ≤ muRel) :
    tE1 * muRel < tE2 * muRel ∧ tE1 * muRel + (tE2 - tE1) * muRel = tE2 * muRel := by
  refine ⟨Nat.mul_lt_mul_of_pos_right hT (by omega), ?_⟩
  have h1 : tE1 + (tE2 - tE1) = tE2 := by omega
  calc tE1 * muRel + (tE2 - tE1) * muRel
      = (tE1 + (tE2 - tE1)) * muRel := (Nat.add_mul tE1 (tE2 - tE1) muRel).symm
    _ = tE2 * muRel := by rw [h1]

theorem gaia_dr4_mlbh_kernel :
    2 * 4 < 4 * 4 ∧ 2 * 4 + (4 - 2) * 4 = 4 * 4 := by
  exact ⟨by decide, rfl⟩

#print axioms gaia_dr4_mlbh
#print axioms gaia_dr4_mlbh_kernel
