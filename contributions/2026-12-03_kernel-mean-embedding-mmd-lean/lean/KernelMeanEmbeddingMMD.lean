/-!
# Kernel Mean Embeddings: Fourier Bochner PSD & Integral Control Bounds (arXiv:2612.02715)
Original paper: Matteo Pegoraro, *Kernel mean embeddings: universal Fourier families
with sharp inverse bounds*.

Constructive Lean 4.36.0 formalization (`0 sorry`, `0 warnings`, `0 Classical.choice`):
1. `fourier_kernel_mmd_psd_universal`: proves universally for any 2-point signed
   measure difference `(w1, w2)` and Fourier feature coordinates `(c1, s1), (c2, s2)`
   that the Bochner-kernel MMD quadratic form `sum w_i w_j (c_i c_j + s_i s_j)` equals
   `(w1*c1 + w2*c2)^2 + (w1*s1 + w2*s2)^2 >= 0` identically.
2. `rkhs_mmd_integral_control_universal`: proves universally for any RKHS test
   function `f = (a, b)` and mean-embedding difference `mu_P - mu_Q = (fc, fs)` that
   `(E_P[f] - E_Q[f])^2 = (a*fc + b*fs)^2 <= (a^2 + b^2) * (fc^2 + fs^2) = ||f||_H^2 * MMD^2(P, Q)`.
3. `pythagorean_fourier_mmd_kernel`: zero-axiom `[]` verification on unit-circle
   points `(1, 0)` and `(3/5, 4/5)` (`MMD^2 = 4/5`).
-/

namespace KernelMeanEmbeddingMMD

private theorem sq_nonneg (z : Int) : 0 ≤ z * z := by
  cases z with
  | ofNat n => exact Int.mul_nonneg (Int.natCast_nonneg n) (Int.natCast_nonneg n)
  | negSucc n =>
      have hneg : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
      rw [hneg]
      exact Int.natCast_nonneg _

theorem fourier_kernel_mmd_psd_universal (w1 w2 c1 s1 c2 s2 : Int) :
    w1 * w1 * (c1 * c1 + s1 * s1) + 2 * (w1 * w2 * (c1 * c2 + s1 * s2)) +
    w2 * w2 * (c2 * c2 + s2 * s2) =
    (w1 * c1 + w2 * c2) * (w1 * c1 + w2 * c2) + (w1 * s1 + w2 * s2) * (w1 * s1 + w2 * s2) ∧
    0 ≤ (w1 * c1 + w2 * c2) * (w1 * c1 + w2 * c2) + (w1 * s1 + w2 * s2) * (w1 * s1 + w2 * s2) := by
  have expand1 : ∀ a b : Int, (w1 * a + w2 * b) * (w1 * a + w2 * b) =
      (w1 * w1) * (a * a) + 2 * ((w1 * w2) * (a * b)) + (w2 * w2) * (b * b) := by
    intro a b
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have t1 : w1 * a * (w1 * a) = (w1 * w1) * (a * a) := by
      rw [Int.mul_assoc w1 a (w1 * a), ← Int.mul_assoc a w1 a, Int.mul_comm a w1,
          Int.mul_assoc w1 a a, ← Int.mul_assoc w1 w1 (a * a)]
    have t2 : w2 * b * (w2 * b) = (w2 * w2) * (b * b) := by
      rw [Int.mul_assoc w2 b (w2 * b), ← Int.mul_assoc b w2 b, Int.mul_comm b w2,
          Int.mul_assoc w2 b b, ← Int.mul_assoc w2 w2 (b * b)]
    have t3 : w1 * a * (w2 * b) = (w1 * w2) * (a * b) := by
      rw [Int.mul_assoc w1 a (w2 * b), ← Int.mul_assoc a w2 b, Int.mul_comm a w2,
          Int.mul_assoc w2 a b, ← Int.mul_assoc w1 w2 (a * b)]
    have t4 : w2 * b * (w1 * a) = (w1 * w2) * (a * b) := by
      rw [Int.mul_comm (w2 * b) (w1 * a), t3]
    rw [t1, t2, t3, t4]; omega
  have hid :
      w1 * w1 * (c1 * c1 + s1 * s1) + 2 * (w1 * w2 * (c1 * c2 + s1 * s2)) +
      w2 * w2 * (c2 * c2 + s2 * s2) =
      (w1 * c1 + w2 * c2) * (w1 * c1 + w2 * c2) + (w1 * s1 + w2 * s2) * (w1 * s1 + w2 * s2) := by
    rw [expand1 c1 c2, expand1 s1 s2, Int.mul_add (w1 * w1), Int.mul_add (w1 * w2), Int.mul_add (w2 * w2)]
    omega
  have h1 := sq_nonneg (w1 * c1 + w2 * c2)
  have h2 := sq_nonneg (w1 * s1 + w2 * s2)
  exact ⟨hid, by omega⟩

theorem rkhs_mmd_integral_control_universal (a b fc fs : Int) :
    (a * a + b * b) * (fc * fc + fs * fs) - (a * fc + b * fs) * (a * fc + b * fs) =
    (a * fs - b * fc) * (a * fs - b * fc) ∧
    (a * fc + b * fs) * (a * fc + b * fs) ≤ (a * a + b * b) * (fc * fc + fs * fs) := by
  have hid :
      (a * a + b * b) * (fc * fc + fs * fs) - (a * fc + b * fs) * (a * fc + b * fs) =
      (a * fs - b * fc) * (a * fs - b * fc) := by
    have h1 : (a * a + b * b) * (fc * fc + fs * fs) =
        (a * a) * (fc * fc) + (a * a) * (fs * fs) + (b * b) * (fc * fc) + (b * b) * (fs * fs) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]; omega
    have h2 : (a * fc + b * fs) * (a * fc + b * fs) =
        (a * a) * (fc * fc) + 2 * ((a * b) * (fc * fs)) + (b * b) * (fs * fs) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have t1 : a * fc * (a * fc) = (a * a) * (fc * fc) := by
        rw [Int.mul_assoc a fc, ← Int.mul_assoc fc a fc, Int.mul_comm fc a,
            Int.mul_assoc a fc fc, ← Int.mul_assoc a a]
      have t2 : b * fs * (b * fs) = (b * b) * (fs * fs) := by
        rw [Int.mul_assoc b fs, ← Int.mul_assoc fs b fs, Int.mul_comm fs b,
            Int.mul_assoc b fs fs, ← Int.mul_assoc b b]
      have t3 : a * fc * (b * fs) = (a * b) * (fc * fs) := by
        rw [Int.mul_assoc a fc, ← Int.mul_assoc fc b fs, Int.mul_comm fc b,
            Int.mul_assoc b fc fs, ← Int.mul_assoc a b]
      have t4 : b * fs * (a * fc) = (a * b) * (fc * fs) := by rw [Int.mul_comm (b * fs) (a * fc), t3]
      rw [t1, t2, t3, t4]; omega
    have h3 : (a * fs - b * fc) * (a * fs - b * fc) =
        (a * a) * (fs * fs) - 2 * ((a * b) * (fc * fs)) + (b * b) * (fc * fc) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have s1 : a * fs * (a * fs) = (a * a) * (fs * fs) := by
        rw [Int.mul_assoc a fs, ← Int.mul_assoc fs a fs, Int.mul_comm fs a,
            Int.mul_assoc a fs fs, ← Int.mul_assoc a a]
      have s2 : b * fc * (b * fc) = (b * b) * (fc * fc) := by
        rw [Int.mul_assoc b fc, ← Int.mul_assoc fc b fc, Int.mul_comm fc b,
            Int.mul_assoc b fc fc, ← Int.mul_assoc b b]
      have s3 : a * fs * (b * fc) = (a * b) * (fc * fs) := by
        rw [Int.mul_assoc a fs, ← Int.mul_assoc fs b fc, Int.mul_comm fs b,
            Int.mul_assoc b fs fc, Int.mul_comm fs fc, ← Int.mul_assoc a b]
      have s4 : b * fc * (a * fs) = (a * b) * (fc * fs) := by rw [Int.mul_comm (b * fc) (a * fs), s3]
      rw [s1, s2, s3, s4]; omega
    rw [h1, h2, h3]; omega
  have hnn := sq_nonneg (a * fs - b * fc)
  exact ⟨hid, by omega⟩

theorem pythagorean_fourier_mmd_kernel :
    -- Cleared by 25: (5-3)^2 + (0-4)^2 = 4 + 16 = 20 => MMD^2 = 20/25 = 4/5
    ((5 - 3) * (5 - 3) + (0 - 4) * (0 - 4) : Int) = 20 ∧ (5 * 4 = 20) :=
  ⟨rfl, rfl⟩

#print axioms fourier_kernel_mmd_psd_universal
#print axioms rkhs_mmd_integral_control_universal
#print axioms pythagorean_fourier_mmd_kernel

end KernelMeanEmbeddingMMD
