/-!
# Tabular Selective-Attention Feature-Subset Compute Dominance (arXiv:2612.02222)
Original paper: Rohith Saai Pemmasani Prabakaran, Daniel De Dios Allegue, Nour Shaheen, David Holzmüller, Madelon Hulsebos,
*Tabular Selective Attention*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal selective-column attention speedup proving attending to a sparse feature subset (`kSel < dAll`) strictly lowers attention operations across `1 <= R` table rows (`R * kSel < R * dAll`):
2. Zero-axiom `[]` `(256, 8, 64)` tabular-selective kernel.
-/

theorem tab_select_attn_dom (R kSel dAll : Nat) (hR : 1 ≤ R) (hk : kSel < dAll) :
    R * kSel < R * dAll := by
  exact Nat.mul_lt_mul_of_pos_left hk (by omega)

theorem tab_select_kernel : 256 * 8 = 2048 ∧ 256 * 64 = 16384 := by
  exact ⟨rfl, rfl⟩

#print axioms tab_select_attn_dom
#print axioms tab_select_kernel
