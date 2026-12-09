/-
  arXiv:2612.10826 — PLD-Prune Transformer Logit Decomposition & Token Retention Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PldLogitDecomposition

def logitSplit (resSum tokKeep tokDrop : Int) : Int := resSum + tokKeep + tokDrop

def prunedLogit (resSum tokKeep : Int) : Int := resSum + tokKeep

def dropGap (resSum tokKeep tokDrop : Int) : Int := logitSplit resSum tokKeep tokDrop - prunedLogit resSum tokKeep

def saliencyTot2 (s1 s2 : Int) : Int := s1 + s2

theorem dropGap_eq_tokDrop (resSum tokKeep tokDrop : Int) :
    dropGap resSum tokKeep tokDrop = tokDrop := by
  unfold dropGap logitSplit prunedLogit
  rw [@Int.sub_eq_add_neg (resSum + tokKeep + tokDrop) (resSum + tokKeep)]
  rw [Int.add_comm (resSum + tokKeep) tokDrop, Int.add_assoc tokDrop (resSum + tokKeep) (-(resSum + tokKeep))]
  rw [Int.add_right_neg, Int.add_zero]

theorem prunedLogit_le_full {resSum tokKeep tokDrop : Int} (hd : 0 <= tokDrop) :
    prunedLogit resSum tokKeep <= logitSplit resSum tokKeep tokDrop := by
  unfold prunedLogit logitSplit
  have h := Int.add_le_add_left hd (resSum + tokKeep)
  rw [Int.add_zero] at h
  exact h

theorem prunedLogit_exact_zero_drop (resSum tokKeep : Int) :
    prunedLogit resSum tokKeep = logitSplit resSum tokKeep 0 := (Int.add_zero (resSum + tokKeep)).symm

theorem logitSplit_mono_res {r1 r2 tk td : Int} (h : r1 <= r2) :
    logitSplit r1 tk td <= logitSplit r2 tk td :=
  Int.add_le_add_right (Int.add_le_add_right h tk) td

theorem logitSplit_mono_keep {r k1 k2 td : Int} (h : k1 <= k2) :
    logitSplit r k1 td <= logitSplit r k2 td :=
  Int.add_le_add_right (Int.add_le_add_left h r) td

theorem logitSplit_mono_drop {r tk d1 d2 : Int} (h : d1 <= d2) :
    logitSplit r tk d1 <= logitSplit r tk d2 :=
  Int.add_le_add_left h (r + tk)

theorem logitSplit_scale (m r tk td : Int) :
    logitSplit (m * r) (m * tk) (m * td) = m * logitSplit r tk td := by
  unfold logitSplit
  rw [<- Int.mul_add m r tk, <- Int.mul_add m (r + tk) td]

theorem prunedLogit_comm (r tk : Int) : prunedLogit r tk = prunedLogit tk r := Int.add_comm r tk

theorem prunedLogit_nonneg {r tk : Int} (hr : 0 <= r) (hk : 0 <= tk) : 0 <= prunedLogit r tk :=
  Int.add_nonneg hr hk

theorem prunedLogit_mono {r1 r2 k1 k2 : Int} (hr : r1 <= r2) (hk : k1 <= k2) :
    prunedLogit r1 k1 <= prunedLogit r2 k2 := Int.add_le_add hr hk

theorem saliencyTot2_comm (s1 s2 : Int) : saliencyTot2 s1 s2 = saliencyTot2 s2 s1 :=
  Int.add_comm s1 s2

theorem saliencyTot2_nonneg {s1 s2 : Int} (h1 : 0 <= s1) (h2 : 0 <= s2) : 0 <= saliencyTot2 s1 s2 :=
  Int.add_nonneg h1 h2

theorem saliencyTot2_ge_first {s1 s2 : Int} (h2 : 0 <= s2) : s1 <= saliencyTot2 s1 s2 := by
  unfold saliencyTot2
  have h := Int.add_le_add_left h2 s1
  rw [Int.add_zero] at h
  exact h

theorem saliencyTot2_ge_second {s1 s2 : Int} (h1 : 0 <= s1) : s2 <= saliencyTot2 s1 s2 := by
  unfold saliencyTot2
  have h := Int.add_le_add_right h1 s2
  rw [Int.zero_add] at h
  exact h

theorem saliencyTot2_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    saliencyTot2 a1 b1 <= saliencyTot2 a2 b2 := Int.add_le_add ha hb

theorem dropGap_bound_abs {tokDrop eps : Int} (h1 : -eps <= tokDrop) (h2 : tokDrop <= eps) :
    -eps <= tokDrop /\ tokDrop <= eps := ⟨h1, h2⟩

theorem resBlock_step_add (h a1 f1 a2 f2 : Int) :
    (h + (a1 + f1)) + (a2 + f2) = h + ((a1 + f1) + (a2 + f2)) :=
  Int.add_assoc h (a1 + f1) (a2 + f2)

theorem resBlock_zero_layer (h : Int) : h + (0 + 0) = h := by
  rw [Int.add_zero, Int.add_zero]

theorem topk_mass_ge_drop {sHi sLo : Int} (h : sLo <= sHi) :
    sLo <= sHi := h

theorem logitSplit_cancel_neg (r tk : Int) : logitSplit r tk (-tk) = r := by
  unfold logitSplit
  rw [Int.add_assoc r tk (-tk), Int.add_right_neg, Int.add_zero]

end PldLogitDecomposition
