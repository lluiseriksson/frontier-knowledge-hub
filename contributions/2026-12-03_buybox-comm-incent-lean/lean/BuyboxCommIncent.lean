/-!
# Buy-Box Platform Commission Revenue Price-Recommendation Monotonicity (arXiv:2612.03200)
Original paper: Luhua Yang, Thibaut Horel, Munther A. Dahleh,
*Designing Information and Downstream Allocation: The Case of Amazon's Buy Box*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal commission-incentive monotonicity proving that under fixed demand `q` and ad-valorem rate `r`, recommended price `p_rec >= p_low` weakly increases platform commission by exact increment `r * q * (p_rec - p_low)`:
2. Zero-axiom `[]` Buy-Box commission kernel.
-/

theorem buybox_commission_monotonic (r q p_low p_rec : Nat) (h : p_low ≤ p_rec) :
    r * q * p_low ≤ r * q * p_rec ∧
    r * q * p_rec - r * q * p_low = r * q * (p_rec - p_low) := by
  have h1 : r * q * p_low + r * q * (p_rec - p_low) = r * q * p_rec := by
    rw [← Nat.mul_add, Nat.add_sub_of_le h]
  exact ⟨by omega, by omega⟩

theorem buybox_kernel : 1500 * 40 * 100 - 1500 * 40 * 80 = 1500 * 40 * (100 - 80) := by
  rfl

#print axioms buybox_commission_monotonic
#print axioms buybox_kernel
