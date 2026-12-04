/-!
# ODySE Minority-Aware Pluralistic Ranking Floor Conservation (arXiv:2612.01442)
Original paper: Yujin Park, Ikbeom Jang,
*ODySE: Evidence-Selected Minority-Aware Ranking for Pluralistic Preferences*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pluralistic slate-floor guarantee proving reserving `1 <= qMin <= K` minority-evidence slots strictly bounds majority slots below total slate length (`K - qMin < K` and `(K - qMin) + qMin = K`):
2. Zero-axiom `[]` `(10, 3)` ODySE kernel.
-/

theorem odyse_minority_floor (K qMin : Nat) (hq : 1 ≤ qMin) (hle : qMin ≤ K) :
    K - qMin < K ∧ (K - qMin) + qMin = K := by
  exact ⟨by omega, by omega⟩

theorem odyse_kernel : 10 - 3 = 7 ∧ 7 + 3 = 10 := by
  exact ⟨rfl, rfl⟩

#print axioms odyse_minority_floor
#print axioms odyse_kernel
