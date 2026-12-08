/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11273
  Cao, Ding, Zhang, Wang, Li & Lin — MVC-EM Flip Conservation & Vote Consensus
  (20 theorems, Init-only).
-/

namespace MultiviewSemanticConsistencyBounds

def stableCnt (valid flips : Int) : Int := valid - flips

def consensusGap (votes maxCnt : Int) : Int := votes - maxCnt

def pigeonholeExcess (k maxCnt votes : Int) : Int := k * maxCnt - votes

theorem stable_plus_flips (valid flips : Int) : stableCnt valid flips + flips = valid :=
  Int.sub_add_cancel valid flips

theorem stableCnt_nonneg {valid flips : Int} (h : flips <= valid) : 0 <= stableCnt valid flips :=
  Int.sub_nonneg_of_le h

theorem stableCnt_le_valid {valid flips : Int} (h : 0 <= flips) : stableCnt valid flips <= valid :=
  Int.sub_le_self valid h

theorem stableCnt_all_stable (valid : Int) : stableCnt valid 0 = valid :=
  Int.sub_zero valid

theorem stableCnt_all_flipped (valid : Int) : stableCnt valid valid = 0 :=
  Int.sub_self valid

theorem stableCnt_anti_flips {valid f1 f2 : Int} (h : f1 <= f2) :
    stableCnt valid f2 <= stableCnt valid f1 :=
  Int.sub_le_sub_left h valid

theorem stableCnt_mono_valid {v1 v2 flips : Int} (h : v1 <= v2) :
    stableCnt v1 flips <= stableCnt v2 flips :=
  Int.sub_le_sub_right h flips

theorem stableCnt_shift (valid flips c : Int) :
    stableCnt (valid + c) (flips + c) = stableCnt valid flips :=
  Int.add_sub_add_right valid c flips

theorem consensusGap_nonneg {votes maxCnt : Int} (h : maxCnt <= votes) :
    0 <= consensusGap votes maxCnt :=
  Int.sub_nonneg_of_le h

theorem consensusGap_unanimous (v : Int) : consensusGap v v = 0 :=
  Int.sub_self v

theorem consensusGap_le_votes {votes maxCnt : Int} (h : 0 <= maxCnt) :
    consensusGap votes maxCnt <= votes :=
  Int.sub_le_self votes h

theorem consensusGap_anti_max {votes m1 m2 : Int} (h : m1 <= m2) :
    consensusGap votes m2 <= consensusGap votes m1 :=
  Int.sub_le_sub_left h votes

theorem consensusGap_mono_votes {v1 v2 maxCnt : Int} (h : v1 <= v2) :
    consensusGap v1 maxCnt <= consensusGap v2 maxCnt :=
  Int.sub_le_sub_right h maxCnt

theorem pigeonholeExcess_nonneg {k maxCnt votes : Int} (h : votes <= k * maxCnt) :
    0 <= pigeonholeExcess k maxCnt votes :=
  Int.sub_nonneg_of_le h

theorem pigeonholeExcess_mono_k {k1 k2 maxCnt votes : Int} (hk : k1 <= k2) (hm : 0 <= maxCnt) :
    pigeonholeExcess k1 maxCnt votes <= pigeonholeExcess k2 maxCnt votes :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hk hm) votes

theorem pigeonholeExcess_mono_max {k max1 max2 votes : Int} (hk : 0 <= k) (hm : max1 <= max2) :
    pigeonholeExcess k max1 votes <= pigeonholeExcess k max2 votes :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hm hk) votes

theorem unanimous_classes_excess {k v : Int} (hk : 1 <= k) (hv : 0 <= v) :
    0 <= pigeonholeExcess k v v := by
  unfold pigeonholeExcess
  have hkv : 1 * v <= k * v := Int.mul_le_mul_of_nonneg_right hk hv
  rw [Int.one_mul] at hkv
  exact Int.sub_nonneg_of_le hkv

theorem stableCnt_sample : stableCnt 1200 75 = 1125 := rfl

theorem consensusGap_sample : consensusGap 5 3 = 2 := rfl

theorem pigeonholeExcess_sample : pigeonholeExcess 5 3 5 = 10 := rfl

end MultiviewSemanticConsistencyBounds
