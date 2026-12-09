/-
  arXiv:2612.10866 — ReLI Reconstructive Late-Interaction MaxSim & Fused Evidence Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ReliMaxSimEvidenceBound

def max2 (a b : Int) : Int := if _ : a <= b then b else a

def min2 (a b : Int) : Int := if _ : a <= b then a else b

def maxSim2 (s1a s1b s2a s2b : Int) : Int := max2 s1a s1b + max2 s2a s2b

def fuseEv (eWin eResp : Int) : Int := max2 eWin eResp

def normDen (sTot floorEps : Int) : Int := max2 sTot floorEps

def respBudget (nP rRound : Int) : Int := min2 nP (max2 64 rRound)

theorem max2_ge_left (a b : Int) : a <= max2 a b := by
  unfold max2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl a

theorem max2_ge_right (a b : Int) : b <= max2 a b := by
  unfold max2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl b
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total a b with
    | Or.inl hab => exact False.elim (h hab)
    | Or.inr hba => exact hba

theorem min2_le_left (a b : Int) : min2 a b <= a := by
  unfold min2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_refl a
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total a b with
    | Or.inl hab => exact False.elim (h hab)
    | Or.inr hba => exact hba

theorem min2_le_right (a b : Int) : min2 a b <= b := by
  unfold min2
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl b

theorem max2_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    max2 a1 b1 <= max2 a2 b2 := by
  unfold max2
  match (inferInstance : Decidable (a1 <= b1)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_trans hb (max2_ge_right a2 b2)
  | isFalse h => rw [dite_eq_right h]; exact Int.le_trans ha (max2_ge_left a2 b2)

theorem maxSim2_ge_diag (s1a s1b s2a s2b : Int) : s1a + s2b <= maxSim2 s1a s1b s2a s2b :=
  Int.add_le_add (max2_ge_left s1a s1b) (max2_ge_right s2a s2b)

theorem maxSim2_ge_first_cols (s1a s1b s2a s2b : Int) : s1a + s2a <= maxSim2 s1a s1b s2a s2b :=
  Int.add_le_add (max2_ge_left s1a s1b) (max2_ge_left s2a s2b)

theorem maxSim2_ge_second_cols (s1a s1b s2a s2b : Int) : s1b + s2b <= maxSim2 s1a s1b s2a s2b :=
  Int.add_le_add (max2_ge_right s1a s1b) (max2_ge_right s2a s2b)

theorem maxSim2_nonneg {s1a s1b s2a s2b : Int} (h1 : 0 <= s1a) (h2 : 0 <= s2a) :
    0 <= maxSim2 s1a s1b s2a s2b :=
  Int.le_trans (Int.add_nonneg h1 h2) (maxSim2_ge_first_cols s1a s1b s2a s2b)

theorem maxSim2_mono {a1 b1 a2 b2 c1 d1 c2 d2 : Int}
    (ha : a1 <= c1) (hb : b1 <= d1) (hc : a2 <= c2) (hd : b2 <= d2) :
    maxSim2 a1 b1 a2 b2 <= maxSim2 c1 d1 c2 d2 :=
  Int.add_le_add (max2_mono ha hb) (max2_mono hc hd)

theorem maxSim2_le_top {top s1a s1b s2a s2b : Int}
    (h1a : s1a <= top) (h1b : s1b <= top) (h2a : s2a <= top) (h2b : s2b <= top) :
    maxSim2 s1a s1b s2a s2b <= top + top := by
  have h1 : max2 s1a s1b <= top := by
    unfold max2
    match (inferInstance : Decidable (s1a <= s1b)) with
    | isTrue h => rw [dite_eq_left h]; exact h1b
    | isFalse h => rw [dite_eq_right h]; exact h1a
  have h2 : max2 s2a s2b <= top := by
    unfold max2
    match (inferInstance : Decidable (s2a <= s2b)) with
    | isTrue h => rw [dite_eq_left h]; exact h2b
    | isFalse h => rw [dite_eq_right h]; exact h2a
  exact Int.add_le_add h1 h2

theorem fuseEv_ge_win (eWin eResp : Int) : eWin <= fuseEv eWin eResp :=
  max2_ge_left eWin eResp

theorem fuseEv_ge_resp (eWin eResp : Int) : eResp <= fuseEv eWin eResp :=
  max2_ge_right eWin eResp

theorem fuseEv_nonneg {eWin eResp : Int} (hw : 0 <= eWin) : 0 <= fuseEv eWin eResp :=
  Int.le_trans hw (fuseEv_ge_win eWin eResp)

theorem fuseEv_le_one {eWin eResp : Int} (hw : eWin <= 1) (hr : eResp <= 1) :
    fuseEv eWin eResp <= 1 := by
  unfold fuseEv max2
  match (inferInstance : Decidable (eWin <= eResp)) with
  | isTrue h => rw [dite_eq_left h]; exact hr
  | isFalse h => rw [dite_eq_right h]; exact hw

theorem normDen_ge_floor (sTot floorEps : Int) : floorEps <= normDen sTot floorEps :=
  max2_ge_right sTot floorEps

theorem normDen_pos {sTot floorEps : Int} (hf : 0 < floorEps) : 0 < normDen sTot floorEps :=
  Int.lt_of_lt_of_le hf (normDen_ge_floor sTot floorEps)

theorem normDen_ge_sum (sTot floorEps : Int) : sTot <= normDen sTot floorEps :=
  max2_ge_left sTot floorEps

theorem respBudget_le_nP (nP rRound : Int) : respBudget nP rRound <= nP :=
  min2_le_left nP (max2 64 rRound)

theorem respBudget_nonneg {nP : Int} (hn : 0 <= nP) (rRound : Int) :
    0 <= respBudget nP rRound := by
  unfold respBudget min2
  have h64 : 0 <= max2 64 rRound := Int.le_trans (by decide : (0 : Int) <= 64) (max2_ge_left 64 rRound)
  match (inferInstance : Decidable (nP <= max2 64 rRound)) with
  | isTrue h => rw [dite_eq_left h]; exact hn
  | isFalse h => rw [dite_eq_right h]; exact h64

end ReliMaxSimEvidenceBound
