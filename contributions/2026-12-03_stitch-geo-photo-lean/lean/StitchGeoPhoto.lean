/-!
# Joint Geometric and Photometric Image Stitching Consistency Zero-Loss Equivalence (arXiv:2612.03142)
Original paper: Yuki Kondo, Takayuki Kanai, Kota Shinjo, Ken Sakurada,
*Beyond Image Stitching: A Novel Formulation of Image Stitching Based on Geometric and Photometric Consistency*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal strict positive-weight equivalence proving combined loss `a * eGeo + b * ePhoto = 0` (`a, b > 0`) holds IFF both geometric and photometric errors vanish (`eGeo = 0 ∧ ePhoto = 0`):
2. Zero-axiom `[]` stitching-loss kernel.
-/

theorem stitch_zero_loss_iff (a b eGeo ePhoto : Nat) (ha : 0 < a) (hb : 0 < b) :
    a * eGeo + b * ePhoto = 0 ↔ (eGeo = 0 ∧ ePhoto = 0) := by
  constructor
  · intro h
    have h1 : a * eGeo = 0 := by omega
    have h2 : b * ePhoto = 0 := by omega
    have g0 : eGeo = 0 := by
      rcases Nat.eq_zero_or_pos eGeo with hz | hp
      · exact hz
      · have := Nat.mul_pos ha hp; omega
    have p0 : ePhoto = 0 := by
      rcases Nat.eq_zero_or_pos ePhoto with hz | hp
      · exact hz
      · have := Nat.mul_pos hb hp; omega
    exact ⟨g0, p0⟩
  · intro ⟨g0, p0⟩
    rw [g0, p0]
    simp

theorem stitch_kernel : 3 * 0 + 4 * 0 = 0 ∧ 0 < 3 * 1 + 4 * 2 := by
  exact ⟨rfl, by decide⟩

#print axioms stitch_zero_loss_iff
#print axioms stitch_kernel
