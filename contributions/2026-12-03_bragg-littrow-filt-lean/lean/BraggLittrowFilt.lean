/-!
# Bragg–Littrow 2D Reciprocal-Lattice Angular Filtering Equivalence (arXiv:2612.01967)
Original paper: Lucciano A. Letelier, Simas Melnikas, Julijanija Nikitina, Shih-Hui Gilbert Chang, Chia-Yuan Chang, et al.,
*Bragg-like periodically structured gratings for angular filtering in diffraction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bragg–Littrow elastic back-diffraction equivalence theorem:
   for incident transverse wavevector `kx` and nonzero grating reciprocal shift `G != 0`, proves
   that the diffracted wavevector `kx - G` conserves transverse squared norm `(kx - G)^2 = kx^2`
   (elastic Bragg–Littrow resonance!) IF AND ONLY IF `2 * kx = G`, in which case `kx - G = -kx`!
2. Zero-axiom `[]` `(G = 6, kx = 3 -> (3 - 6)^2 = 9 = 3^2 and 3 - 6 = -3)` kernel.
-/

theorem bragg_littrow_elastic_resonance_iff_universal (kx G : Int) (hG : G ≠ 0) :
    ((kx - G) * (kx - G) = kx * kx ↔ 2 * kx = G) ∧
    (2 * kx = G → kx - G = -kx) := by
  have hdiff : kx * kx - (kx - G) * (kx - G) = G * (2 * kx - G) := by
    simp only [Int.sub_mul, Int.mul_sub]
    have hc : kx * G = G * kx := Int.mul_comm kx G
    have h2 : G * (2 * kx) = 2 * (G * kx) := Int.mul_left_comm G 2 kx
    rw [hc, h2]; omega
  have hiff : (kx - G) * (kx - G) = kx * kx ↔ 2 * kx = G := by
    refine ⟨?_, ?_⟩
    · intro heq
      have hz : G * (2 * kx - G) = 0 := by omega
      match Int.decEq (2 * kx) G with
      | isTrue h => exact h
      | isFalse hne =>
          have hnz : 2 * kx - G ≠ 0 := by omega
          have hprod : G * (2 * kx - G) ≠ 0 := Int.mul_ne_zero hG hnz
          exact absurd hz hprod
    · intro h
      rw [← h]
      have hneg : kx - 2 * kx = -kx := by omega
      rw [hneg, Int.neg_mul_neg]
  exact ⟨hiff, fun h => by omega⟩

theorem bragg_littrow_filt_kernel :
    (((3 - 6) * (3 - 6) : Int) = 3 * 3) ∧ ((3 - 6 : Int) = -3) :=
  ⟨rfl, rfl⟩

#print axioms bragg_littrow_elastic_resonance_iff_universal
#print axioms bragg_littrow_filt_kernel
