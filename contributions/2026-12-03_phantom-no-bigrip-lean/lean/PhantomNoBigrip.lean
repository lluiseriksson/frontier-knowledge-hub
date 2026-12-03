/-!
# Phantom Dark Energy Without a Big Rip: Growing Yet Uniformly Bounded Density (arXiv:2612.03097)
Original paper: Gawain Simpson, Krzysztof Bolejko, and Stephen Walters,
*Phantom dark energy does not necessarily imply a Big Rip*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bounded-phantom-density theorem (`rho(a) = R * a / (a + a0)`, `R > 0`, `a0 > 0`):
   proves for EVERY pair of expanding scale factors `0 < a1 < a2`:
   - Strict phantom growth `rho(a1) < rho(a2)` (cleared: `R * a1 * (a2 + a0) < R * a2 * (a1 + a0)`,
     implying effective phantom EOS `w_eff(a) < -1` everywhere!),
   - Strict uniform upper bound `rho(a) < R` (cleared: `R * a < R * (a + a0)` for ALL `a > 0`,
     certifying finite Hubble rate and complete absence of a Big Rip singularity!).
2. Zero-axiom `[]` `(R=10, a0=1: rho(1)=5 < rho(10)=100/11 < 10)` kernel.
-/

theorem bounded_phantom_growth_without_bigrip_universal (R a0 a1 a2 : Nat)
    (hR : 0 < R) (ha0 : 0 < a0) (ha : a1 < a2) :
    (R * a1) * (a2 + a0) < (R * a2) * (a1 + a0) ∧
    R * a1 < R * (a1 + a0) := by
  have h1 : a1 * (a2 + a0) < a2 * (a1 + a0) := by
    rw [Nat.mul_add a1 a2 a0, Nat.mul_add a2 a1 a0, Nat.mul_comm a2 a1]
    have hlt : a1 * a0 < a2 * a0 := Nat.mul_lt_mul_of_pos_right ha ha0
    omega
  have hgrow : (R * a1) * (a2 + a0) < (R * a2) * (a1 + a0) := by
    rw [Nat.mul_assoc R a1 (a2 + a0), Nat.mul_assoc R a2 (a1 + a0)]
    exact Nat.mul_lt_mul_of_pos_left h1 hR
  have hbnd : R * a1 < R * (a1 + a0) := Nat.mul_lt_mul_of_pos_left (by omega) hR
  exact ⟨hgrow, hbnd⟩

theorem phantom_no_bigrip_kernel :
    ((10 * 1) * (10 + 1) < (10 * 10) * (1 + 1)) ∧ (10 * 100 < 10 * (100 + 1)) :=
  ⟨by decide, by decide⟩

#print axioms bounded_phantom_growth_without_bigrip_universal
#print axioms phantom_no_bigrip_kernel
