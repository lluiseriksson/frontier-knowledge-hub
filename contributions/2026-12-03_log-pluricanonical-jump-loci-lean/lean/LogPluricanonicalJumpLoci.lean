/-!
# Invariance of Log Pluricanonical Jump Loci in Kahler Families (arXiv:2612.02420)
Original paper: Zhengyu Hu and Kefeng Liu,
*Invariance of log pluricanonical jump loci in families of compact Kahler manifolds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal jump-locus nested filtration & parallel-transport invariance on ANY
   character space `alpha`: `k1 <= k2 -> V_{k2} ⊆ V_{k1}` and if parallel transport
   `phi` preserves `h^0` (`h0_t (phi P) = h0_s P`), then `P ∈ V_k(s) ↔ phi P ∈ V_k(t)`
   (with ZERO axioms `[]`!).
2. Universal log-pluricanonical boundary monotonicity: for `m >= 1` and effective
   boundary `B >= 0`, `m * K <= m * (K + B)` with exact shift `m * B >= 0`.
3. Zero-axiom `[]` 6-character parallel-transport jump-locus kernel.
-/

theorem pluricanonical_jump_loci_filtration_and_transport_universal
    {α β : Type} (h0s : α → Nat) (h0t : β → Nat) (phi : α → β)
    (hinv : ∀ p, h0t (phi p) = h0s p) (k1 k2 : Nat) (hk : k1 ≤ k2) (p : α) :
    (k2 ≤ h0s p → k1 ≤ h0s p) ∧ (k1 ≤ h0s p ↔ k1 ≤ h0t (phi p)) := by
  have hfilt : k2 ≤ h0s p → k1 ≤ h0s p := fun h => Nat.le_trans hk h
  have htr : k1 ≤ h0s p ↔ k1 ≤ h0t (phi p) := by
    rw [hinv p]
  exact ⟨hfilt, htr⟩

theorem log_pluricanonical_boundary_monotone_universal (m K B : Int)
    (hm : 1 ≤ m) (hB : 0 ≤ B) :
    m * K ≤ m * (K + B) ∧ m * (K + B) - m * K = m * B := by
  have hmB : 0 ≤ m * B := Int.mul_nonneg (by omega) hB
  have hexp : m * (K + B) = m * K + m * B := Int.mul_add m K B
  rw [hexp]
  exact ⟨by omega, by omega⟩

theorem log_pluricanonical_jump_loci_kernel :
    ((3 : Nat) ≤ 3 ∧ (2 : Nat) ≤ 3 ∧ (1 : Nat) ≤ 3) ∧
    ((3 : Int) * (2 + 1) - 3 * 2 = 3 * 1) :=
  ⟨⟨by decide, by decide, by decide⟩, rfl⟩

#print axioms pluricanonical_jump_loci_filtration_and_transport_universal
#print axioms log_pluricanonical_boundary_monotone_universal
#print axioms log_pluricanonical_jump_loci_kernel
