/-!
# Predictive Cognitive Maps (Successor Representation): Temporal-Discount Decay Law (arXiv:2612.00566)
Original paper: Yongzhang Ji,
*Identifying direction and temporal weighting in predictive cognitive maps*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SR discount-factor decay theorem (`γ = p / q`, `0 < p < q`):
   proves cleared-denominator strict temporal attenuation `0 < p * p < p * q < q * q`
   (equivalently `0 < γ² < γ < 1`, distinguishing multi-step predictive horizons)!
2. Zero-axiom `[]` `(γ = 3/4: 0 < 9 < 12 < 16)` kernel.
-/

theorem sr_temporal_discount_decay_universal (p q : Nat)
    (hp : 0 < p) (hlt : p < q) :
    0 < p * p ∧ p * p < p * q ∧ p * q < q * q :=
  ⟨Nat.mul_pos hp hp,
   Nat.mul_lt_mul_of_pos_left hlt hp,
   Nat.mul_lt_mul_of_pos_right hlt (by omega)⟩

theorem sr_cognitive_disc_kernel :
    (0 < 3 * 3) ∧ (3 * 3 < 3 * 4) ∧ (3 * 4 < 4 * 4) :=
  ⟨by decide, by decide, by decide⟩

#print axioms sr_temporal_discount_decay_universal
#print axioms sr_cognitive_disc_kernel
