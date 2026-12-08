/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11260
  Yu, Lou & Yu — Overview-Focus Sequence Concatenation & Block Complexity
  (20 theorems, Init-only).
-/

namespace OverviewFocusSequenceConcat

def seqLen (no nf : Int) : Int := no + nf

def jointAttnPairs (no nf : Int) : Int := seqLen no nf * seqLen no nf

def blockAttnDecomp (no nf : Int) : Int := no * no + 2 * (no * nf) + nf * nf

def totalLoss (ceTask lam ceAux : Int) : Int := ceTask + lam * ceAux

theorem jointAttnPairs_eq_decomp (no nf : Int) :
    jointAttnPairs no nf = blockAttnDecomp no nf := by
  unfold jointAttnPairs seqLen blockAttnDecomp
  rw [Int.add_mul no nf (no + nf), Int.mul_add no no nf, Int.mul_add nf no nf]
  rw [Int.mul_comm nf no, Int.two_mul (no * nf)]
  rw [Int.add_assoc (no * no) (no * nf) (no * nf + nf * nf), <- Int.add_assoc (no * nf) (no * nf) (nf * nf)]
  rw [<- Int.add_assoc (no * no) (no * nf + no * nf) (nf * nf)]

theorem jointAttnPairs_nonneg (no nf : Int) : 0 <= jointAttnPairs no nf := by
  unfold jointAttnPairs
  match Int.le_total 0 (seqLen no nf) with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg (seqLen no nf) (seqLen no nf)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem jointAttnPairs_symm (no nf : Int) : jointAttnPairs no nf = jointAttnPairs nf no := by
  unfold jointAttnPairs seqLen
  rw [Int.add_comm no nf]

theorem jointAttnPairs_no_overview (nf : Int) : jointAttnPairs 0 nf = nf * nf := by
  unfold jointAttnPairs seqLen
  rw [Int.zero_add]

theorem jointAttnPairs_no_focus (no : Int) : jointAttnPairs no 0 = no * no := by
  unfold jointAttnPairs seqLen
  rw [Int.add_zero]

theorem jointAttnPairs_equal (n : Int) : jointAttnPairs n n = 4 * (n * n) := by
  unfold jointAttnPairs seqLen
  rw [<- Int.two_mul n, Int.mul_assoc 2 n (2 * n), Int.mul_comm n (2 * n)]
  rw [Int.mul_assoc 2 n n, <- Int.mul_assoc 2 2 (n * n)]
  rfl

theorem jointAttnPairs_ge_sum_sq {no nf : Int} (ho : 0 <= no) (hf : 0 <= nf) :
    no * no + nf * nf <= jointAttnPairs no nf := by
  rw [jointAttnPairs_eq_decomp]
  unfold blockAttnDecomp
  rw [Int.add_assoc (no * no) (2 * (no * nf)) (nf * nf), Int.add_comm (2 * (no * nf)) (nf * nf)]
  rw [<- Int.add_assoc (no * no) (nf * nf) (2 * (no * nf))]
  exact Int.le_add_of_nonneg_right
    (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.mul_nonneg ho hf))

theorem crossBlock_nonneg {no nf : Int} (ho : 0 <= no) (hf : 0 <= nf) :
    0 <= 2 * (no * nf) :=
  Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.mul_nonneg ho hf)

theorem seqLen_mono_no {o1 o2 nf : Int} (h : o1 <= o2) : seqLen o1 nf <= seqLen o2 nf :=
  Int.add_le_add_right h nf

theorem seqLen_mono_nf {no f1 f2 : Int} (h : f1 <= f2) : seqLen no f1 <= seqLen no f2 :=
  Int.add_le_add_left h no

theorem jointAttnPairs_mono {o1 o2 f1 f2 : Int}
    (ho0 : 0 <= o1) (hf0 : 0 <= f1) (ho : o1 <= o2) (hf : f1 <= f2) :
    jointAttnPairs o1 f1 <= jointAttnPairs o2 f2 := by
  unfold jointAttnPairs
  have hs0 : 0 <= seqLen o1 f1 := Int.add_nonneg ho0 hf0
  have hs : seqLen o1 f1 <= seqLen o2 f2 := Int.add_le_add ho hf
  exact Int.mul_le_mul hs hs hs0 (Int.le_trans hs0 hs)

theorem totalLoss_ge_task {ceTask lam ceAux : Int} (hl : 0 <= lam) (ha : 0 <= ceAux) :
    ceTask <= totalLoss ceTask lam ceAux :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg hl ha)

theorem totalLoss_no_aux (ceTask ceAux : Int) : totalLoss ceTask 0 ceAux = ceTask := by
  unfold totalLoss
  rw [Int.zero_mul, Int.add_zero]

theorem totalLoss_mono_task {t1 t2 lam ceAux : Int} (h : t1 <= t2) :
    totalLoss t1 lam ceAux <= totalLoss t2 lam ceAux :=
  Int.add_le_add_right h (lam * ceAux)

theorem totalLoss_mono_lam {ceTask l1 l2 ceAux : Int} (hl : l1 <= l2) (ha : 0 <= ceAux) :
    totalLoss ceTask l1 ceAux <= totalLoss ceTask l2 ceAux :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hl ha) ceTask

theorem totalLoss_mono_aux {ceTask lam a1 a2 : Int} (hl : 0 <= lam) (ha : a1 <= a2) :
    totalLoss ceTask lam a1 <= totalLoss ceTask lam a2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left ha hl) ceTask

theorem totalLoss_shift (ceTask c lam ceAux : Int) :
    totalLoss (ceTask + c) lam ceAux = totalLoss ceTask lam ceAux + c := by
  unfold totalLoss
  rw [Int.add_assoc ceTask c (lam * ceAux), Int.add_comm c (lam * ceAux), <- Int.add_assoc ceTask (lam * ceAux) c]

theorem jointAttnPairs_sample : jointAttnPairs 49 196 = 60025 := rfl

theorem blockAttnDecomp_sample : blockAttnDecomp 49 196 = 60025 := rfl

theorem totalLoss_sample : totalLoss 30 2 5 = 40 := rfl

end OverviewFocusSequenceConcat
