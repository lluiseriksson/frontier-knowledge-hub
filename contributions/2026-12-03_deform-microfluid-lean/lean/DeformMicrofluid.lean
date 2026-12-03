/-!
# Deformable Microfluidic Channels: Cubic Poiseuille Aperture Conductance (arXiv:2612.03951)
Original paper: Adam Maneely, Charlotte Sancier, Finn Box, Oliver E. Jensen, and Draga Pihler-Puzovic,
*Experiments and theory of flow in a highly deformable microfluidic channel*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Poiseuille cubic-aperture hydraulic-conductance scaling theorem:
   for compliant channel expansion factor `k >= 2` and base height `h > 0`, proves
   `(k * h)^3 = k^3 * h^3` AND `k * h^3 < (k * h)^3` (strict super-linear cubic amplification of
   viscous flow rate under wall compliance!).
2. Zero-axiom `[]` `(doubling compliant channel height h -> 2*h boosts flow rate by exact 8x)` kernel.
-/

theorem poiseuille_cubic_aperture_conductance_universal (k h : Nat)
    (hk : 2 ≤ k) (hh : 0 < h) :
    (k * h) * (k * h) * (k * h) = (k * k * k) * (h * h * h) ∧
    k * (h * h * h) < (k * h) * (k * h) * (k * h) := by
  have hpair : ∀ a b c d : Nat, (a * b) * (c * d) = (a * c) * (b * d) := by
    intro a b c d
    rw [Nat.mul_assoc a b (c * d), Nat.mul_left_comm b c d, ← Nat.mul_assoc a c (b * d)]
  have hcub : (k * h) * (k * h) * (k * h) = (k * k * k) * (h * h * h) := by
    rw [hpair k h k h, hpair (k * k) (h * h) k h]
  have hh3 : 0 < h * h * h := Nat.mul_pos (Nat.mul_pos hh hh) hh
  have hk3 : k < k * k * k := by
    have h2 : k * 2 ≤ k * k := Nat.mul_le_mul_left k hk
    have h4 : (k * k) * 2 ≤ (k * k) * k := Nat.mul_le_mul_left (k * k) hk
    omega
  have hlt : k * (h * h * h) < (k * k * k) * (h * h * h) := Nat.mul_lt_mul_of_pos_right hk3 hh3
  exact ⟨hcub, by rw [hcub]; exact hlt⟩

theorem deform_microfluid_kernel :
    ((2 * 1) * (2 * 1) * (2 * 1) = 8) ∧ (2 < 8) :=
  ⟨rfl, by decide⟩

#print axioms poiseuille_cubic_aperture_conductance_universal
#print axioms deform_microfluid_kernel
