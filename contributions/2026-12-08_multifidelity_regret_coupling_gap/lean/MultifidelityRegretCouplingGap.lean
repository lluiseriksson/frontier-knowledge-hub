/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11493
  Cui & Chen — Multi-Fidelity BO Regret & Autoregressive Discrepancy
  (20 theorems, Init-only).
-/

namespace MultifidelityRegretCouplingGap

def mfRegret (fStar fBest : Int) : Int := fStar - fBest

def koStep (rho fPrev del : Int) : Int := rho * fPrev + del

def budgetSlack (b used : Int) : Int := b - used

theorem mfRegret_nonneg {fStar fBest : Int} (h : fBest <= fStar) :
    0 <= mfRegret fStar fBest :=
  Int.sub_nonneg_of_le h

theorem mfRegret_zero_exact (fStar : Int) : mfRegret fStar fStar = 0 :=
  Int.sub_self fStar

theorem mfRegret_anti_best {fStar b1 b2 : Int} (h : b1 <= b2) :
    mfRegret fStar b2 <= mfRegret fStar b1 :=
  Int.sub_le_sub_left h fStar

theorem mfRegret_mono_star {s1 s2 fBest : Int} (h : s1 <= s2) :
    mfRegret s1 fBest <= mfRegret s2 fBest :=
  Int.sub_le_sub_right h fBest

theorem mfRegret_shift (fStar fBest c : Int) :
    mfRegret (fStar + c) (fBest + c) = mfRegret fStar fBest :=
  Int.add_sub_add_right fStar c fBest

theorem mfRegret_max_noninc (fStar bOld bNew : Int) (h : bOld <= bNew) :
    mfRegret fStar (if bOld <= bNew then bNew else bOld) <= mfRegret fStar bOld := by
  split
  · exact mfRegret_anti_best h
  · next hn => exact absurd h hn

theorem koStep_zero_rho (fPrev del : Int) : koStep 0 fPrev del = del := by
  unfold koStep
  rw [Int.zero_mul, Int.zero_add]

theorem koStep_zero_del (rho fPrev : Int) : koStep rho fPrev 0 = rho * fPrev :=
  Int.add_zero _

theorem koStep_chain3 (r1 r2 d1 d2 d3 : Int) :
    koStep r2 (koStep r1 d1 d2) d3 = r2 * r1 * d1 + r2 * d2 + d3 := by
  unfold koStep
  rw [@Int.mul_add r2 (r1 * d1) d2, <- Int.mul_assoc r2 r1 d1]

theorem koStep_nonneg {rho fPrev del : Int} (hr : 0 <= rho) (hf : 0 <= fPrev) (hd : 0 <= del) :
    0 <= koStep rho fPrev del :=
  Int.add_nonneg (Int.mul_nonneg hr hf) hd

theorem koStep_mono_del {rho fPrev d1 d2 : Int} (h : d1 <= d2) :
    koStep rho fPrev d1 <= koStep rho fPrev d2 :=
  Int.add_le_add_left h (rho * fPrev)

theorem koStep_mono_f {rho f1 f2 del : Int} (hr : 0 <= rho) (h : f1 <= f2) :
    koStep rho f1 del <= koStep rho f2 del :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h hr) del

theorem budgetSlack_feasible {b used : Int} (h : used <= b) :
    0 <= budgetSlack b used :=
  Int.sub_nonneg_of_le h

theorem budgetSlack_anti_used {b u1 u2 : Int} (h : u1 <= u2) :
    budgetSlack b u2 <= budgetSlack b u1 :=
  Int.sub_le_sub_left h b

theorem budgetSlack_step_nonneg {b used c : Int} (hc : 0 <= c) (h : used + c <= b) :
    0 <= budgetSlack b (used + c) /\ budgetSlack b (used + c) <= budgetSlack b used :=
  ⟨Int.sub_nonneg_of_le h, budgetSlack_anti_used (by
    have ha := Int.add_le_add_left hc used
    rw [Int.add_zero] at ha
    exact ha)⟩

theorem budgetSlack_exact (b : Int) : budgetSlack b b = 0 := Int.sub_self b

theorem koStep_unit_rho (fPrev del : Int) : koStep 1 fPrev del = fPrev + del := by
  unfold koStep
  rw [Int.one_mul]

theorem mfRegret_sample : mfRegret 50 42 = 8 := rfl

theorem koStep_sample : koStep 2 3 4 = 10 := rfl

theorem budgetSlack_sample : budgetSlack 100 65 = 35 := rfl

end MultifidelityRegretCouplingGap
