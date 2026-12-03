/-!
# Opaque Geoblocking: Perceived Ban Risk & Enforcement Paradox (arXiv:2612.03460)
Original paper: Haotian Ding,
*Opaque Geoblocking, Perceived Ban Risk, and Gray-Market Circumvention*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal stealth-tool switching incentive monotonicity: whenever the stealth tool
   has lower detection risk (`d2 < d1`), increasing perceived ban penalty `B -> B + dB`
   (`dB > 0`) strictly increases the stealth-vs-cheap utility advantage
   `(d1 - d2) * (v + B + dB) - D*(p2 - p1) > (d1 - d2) * (v + B) - D*(p2 - p1)`.
2. Universal opacity enforcement paradox: fewer total attempts (`Ns < N0`) can strictly
   increase total successful circumventions (`N0 * s1 < Ns * s2`) whenever the stealth
   success gain exceeds attempt deterrence `(Ns * s2 - N0 * s1 > 0)`.
3. Zero-axiom `[]` `100 -> 70` attempts vs `50 -> 63` successful accesses paradox kernel.
-/

theorem geoblocking_ban_risk_stealth_shift_universal (D d1 d2 p1 p2 v B dB : Int)
    (hd : d2 < d1) (hB : 0 < dB) :
    (d1 - d2) * (v + B) - D * (p2 - p1) <
    (d1 - d2) * (v + B + dB) - D * (p2 - p1) := by
  have h1 : 0 < d1 - d2 := by omega
  have h2 : (d1 - d2) * (v + B + dB) = (d1 - d2) * (v + B) + (d1 - d2) * dB := by
    rw [Int.mul_add]
  have h3 : 0 < (d1 - d2) * dB := Int.mul_pos h1 hB
  rw [h2]
  omega

theorem opacity_paradox_successful_access_universal (N0 Ns s1 s2 : Int)
    (hdeter : Ns < N0) (hparadox : N0 * s1 < Ns * s2) :
    0 < N0 - Ns ∧ 0 < Ns * s2 - N0 * s1 := by
  exact ⟨by omega, by omega⟩

theorem opaque_geoblocking_paradox_kernel :
    ((70 : Int) < 100) ∧
    ((100 : Int) * 5 < 70 * 9) ∧
    ((70 : Int) * 9 - 100 * 5 = 130) :=
  ⟨by decide, by decide, rfl⟩

#print axioms geoblocking_ban_risk_stealth_shift_universal
#print axioms opacity_paradox_successful_access_universal
#print axioms opaque_geoblocking_paradox_kernel
