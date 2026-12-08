/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11231
  Degro & Dzubiella — Kovacs GLE Susceptibility Denominator & Piecewise Impulse
  (20 theorems, Init-only).
-/

namespace KovacsGleForcePiecewise

def chiDen (k gamma s kMem : Int) : Int := k + gamma * s + s * kMem

def kovacsImpulse (f1 t1 f2 tw : Int) : Int := f1 * t1 - f2 * tw

theorem chiDen_static (k gamma kMem : Int) : chiDen k gamma 0 kMem = k := by
  unfold chiDen
  rw [Int.mul_zero gamma, Int.zero_mul kMem, Int.add_zero, Int.add_zero]

theorem chiDen_markov (k gamma s : Int) : chiDen k gamma s 0 = k + gamma * s := by
  unfold chiDen
  rw [Int.mul_zero s, Int.add_zero]

theorem chiDen_ge_k {k gamma s kMem : Int} (hg : 0 <= gamma) (hs : 0 <= s) (hm : 0 <= kMem) :
    k <= chiDen k gamma s kMem := by
  unfold chiDen
  have h1 : k <= k + gamma * s := Int.le_add_of_nonneg_right (Int.mul_nonneg hg hs)
  exact Int.le_trans h1 (Int.le_add_of_nonneg_right (Int.mul_nonneg hs hm))

theorem chiDen_pos {k gamma s kMem : Int}
    (hk : 0 < k) (hg : 0 <= gamma) (hs : 0 <= s) (hm : 0 <= kMem) :
    0 < chiDen k gamma s kMem :=
  Int.lt_of_lt_of_le hk (chiDen_ge_k hg hs hm)

theorem chiDen_ge_markov {k gamma s kMem : Int} (hs : 0 <= s) (hm : 0 <= kMem) :
    k + gamma * s <= chiDen k gamma s kMem :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg hs hm)

theorem chiDen_mono_k {k1 k2 gamma s kMem : Int} (h : k1 <= k2) :
    chiDen k1 gamma s kMem <= chiDen k2 gamma s kMem := by
  unfold chiDen
  exact Int.add_le_add_right (Int.add_le_add_right h (gamma * s)) (s * kMem)

theorem chiDen_mono_gamma {k g1 g2 s kMem : Int} (hg : g1 <= g2) (hs : 0 <= s) :
    chiDen k g1 s kMem <= chiDen k g2 s kMem := by
  unfold chiDen
  exact Int.add_le_add_right (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hg hs) k) (s * kMem)

theorem chiDen_mono_mem {k gamma s m1 m2 : Int} (hs : 0 <= s) (hm : m1 <= m2) :
    chiDen k gamma s m1 <= chiDen k gamma s m2 := by
  unfold chiDen
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hm hs) (k + gamma * s)

theorem chiDen_mono_s {k gamma s1 s2 kMem : Int} (hg : 0 <= gamma) (hm : 0 <= kMem) (hs : s1 <= s2) :
    chiDen k gamma s1 kMem <= chiDen k gamma s2 kMem := by
  unfold chiDen
  exact Int.add_le_add
    (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hs hg) k)
    (Int.mul_le_mul_of_nonneg_right hs hm)

theorem chiDen_add_mem (k gamma s m1 m2 : Int) :
    chiDen k gamma s (m1 + m2) = chiDen k gamma s m1 + s * m2 := by
  unfold chiDen
  rw [Int.mul_add s m1 m2, Int.add_assoc (k + gamma * s) (s * m1) (s * m2)]

theorem kovacsImpulse_balanced (f t : Int) : kovacsImpulse f t f t = 0 :=
  Int.sub_self (f * t)

theorem kovacsImpulse_swap (f1 t1 f2 tw : Int) :
    kovacsImpulse f2 tw f1 t1 = -(kovacsImpulse f1 t1 f2 tw) := by
  unfold kovacsImpulse
  exact (Int.neg_sub (f1 * t1) (f2 * tw)).symm

theorem kovacsImpulse_release_only (f1 t1 : Int) : kovacsImpulse f1 t1 0 0 = f1 * t1 := by
  unfold kovacsImpulse
  rw [Int.mul_zero, Int.sub_zero]

theorem kovacsImpulse_quench_only (f2 tw : Int) : kovacsImpulse 0 0 f2 tw = -(f2 * tw) := by
  unfold kovacsImpulse
  rw [Int.zero_mul, Int.zero_sub]

theorem kovacsImpulse_nonneg {f1 t1 f2 tw : Int} (h : f2 * tw <= f1 * t1) :
    0 <= kovacsImpulse f1 t1 f2 tw :=
  Int.sub_nonneg_of_le h

theorem kovacsImpulse_mono_f1 {a b t1 f2 tw : Int} (ht : 0 <= t1) (hf : a <= b) :
    kovacsImpulse a t1 f2 tw <= kovacsImpulse b t1 f2 tw :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hf ht) (f2 * tw)

theorem kovacsImpulse_anti_f2 {f1 t1 a b tw : Int} (ht : 0 <= tw) (hf : a <= b) :
    kovacsImpulse f1 t1 b tw <= kovacsImpulse f1 t1 a tw :=
  Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right hf ht) (f1 * t1)

theorem chiDen_sample : chiDen 4 2 3 5 = 25 := rfl

theorem kovacsImpulse_sample_zero : kovacsImpulse 10 3 15 2 = 0 := rfl

theorem kovacsImpulse_sample_pos : kovacsImpulse 10 4 15 2 = 10 := rfl

end KovacsGleForcePiecewise
