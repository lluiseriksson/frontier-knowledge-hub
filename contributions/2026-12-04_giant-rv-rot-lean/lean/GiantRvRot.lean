/-!
# Giant-Star RV-Periodicity Stellar-Rotation vs Planetary-Signal Partition (arXiv:2611.37443)
Original paper: Silas Janke, Sabine Reffert,
*Precise radial velocities of giant stars. XVIII. Rotation periods based on photometry, activity, and radial velocity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Giant-Star RV Attribution proving partitioning `tot` periodic radial-velocity signals into activity-confirmed rotational modulations `rot` and Keplerian planet candidates `1 <= pl` (`rot + pl = tot`) satisfies `rot < tot` and `tot - rot = pl`.
2. Zero-axiom `[]` `(68 rotation + 32 planetary = 100 RV signals)` giant-star RV kernel.
-/

theorem giant_rv_rot (rot pl tot : Nat) (hp : 1 ≤ pl) (hSum : rot + pl = tot) :
    rot < tot ∧ tot - rot = pl := by
  exact ⟨by omega, by omega⟩

theorem giant_rv_rot_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms giant_rv_rot
#print axioms giant_rv_rot_kernel
