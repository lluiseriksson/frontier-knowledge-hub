/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11688
  Rao & Gopinath — Credit Without Context in Retrieval-Augmented Text-to-SQL
  (20 theorems, Init-only).
-/

namespace GroundedSqlUnfaithfulnessGap

def gdmBit (dm cp tg : Nat) : Nat := dm * cp * tg

def unfaithGap (dm gdm : Nat) : Nat := dm - gdm

theorem gdmBit_le_one {dm cp tg : Nat} (h1 : dm <= 1) (h2 : cp <= 1) (h3 : tg <= 1) :
    gdmBit dm cp tg <= 1 := by
  unfold gdmBit
  exact Nat.le_trans (Nat.mul_le_mul (Nat.mul_le_mul h1 h2) h3) (by decide)

theorem gdmBit_le_dm {cp tg : Nat} (dm : Nat) (h2 : cp <= 1) (h3 : tg <= 1) :
    gdmBit dm cp tg <= dm := by
  unfold gdmBit
  have hp : cp * tg <= 1 := Nat.le_trans (Nat.mul_le_mul h2 h3) (by decide)
  rw [Nat.mul_assoc dm cp tg]
  have h := Nat.mul_le_mul_left dm hp
  rw [Nat.mul_one] at h
  exact h

theorem gdmBit_zero_dm (cp tg : Nat) : gdmBit 0 cp tg = 0 := by
  unfold gdmBit
  rw [Nat.zero_mul, Nat.zero_mul]

theorem gdmBit_zero_cp (dm tg : Nat) : gdmBit dm 0 tg = 0 := by
  unfold gdmBit
  rw [Nat.mul_zero, Nat.zero_mul]

theorem gdmBit_zero_tg (dm cp : Nat) : gdmBit dm cp 0 = 0 :=
  Nat.mul_zero (dm * cp)

theorem gdmBit_all_one : gdmBit 1 1 1 = 1 := rfl

theorem gdmBit_mono_dm {d1 d2 cp tg : Nat} (h : d1 <= d2) :
    gdmBit d1 cp tg <= gdmBit d2 cp tg :=
  Nat.mul_le_mul_right tg (Nat.mul_le_mul_right cp h)

theorem unfaithGap_le_dm (dm gdm : Nat) : unfaithGap dm gdm <= dm :=
  Nat.sub_le dm gdm

theorem unfaithGap_add_gdm {dm gdm : Nat} (h : gdm <= dm) :
    unfaithGap dm gdm + gdm = dm :=
  Nat.sub_add_cancel h

theorem unfaithGap_zero_when_grounded (dm : Nat) : unfaithGap dm dm = 0 :=
  Nat.sub_self dm

theorem unfaithGap_full_when_ungrounded (dm : Nat) : unfaithGap dm 0 = dm :=
  Nat.sub_zero dm

theorem unfaithGap_mono_dm {d1 d2 gdm : Nat} (h : d1 <= d2) :
    unfaithGap d1 gdm <= unfaithGap d2 gdm :=
  Nat.sub_le_sub_right h gdm

theorem unfaithGap_anti_gdm {dm g1 g2 : Nat} (h : g1 <= g2) :
    unfaithGap dm g2 <= unfaithGap dm g1 :=
  Nat.sub_le_sub_left h dm

theorem unfaithGap_le_one {dm gdm : Nat} (hd : dm <= 1) :
    unfaithGap dm gdm <= 1 :=
  Nat.le_trans (unfaithGap_le_dm dm gdm) hd

theorem unfaith_sum_two (d1 g1 d2 g2 : Nat) (h1 : g1 <= d1) (h2 : g2 <= d2) :
    (unfaithGap d1 g1 + unfaithGap d2 g2) + (g1 + g2) = d1 + d2 := by
  unfold unfaithGap
  rw [Nat.add_assoc (d1 - g1) (d2 - g2) (g1 + g2)]
  rw [Nat.add_comm g1 g2, <- Nat.add_assoc (d2 - g2) g2 g1, Nat.sub_add_cancel h2]
  rw [Nat.add_comm d2 g1, <- Nat.add_assoc (d1 - g1) g1 d2, Nat.sub_add_cancel h1]

theorem gex_ungrounded_zero (dm : Nat) : unfaithGap dm (gdmBit dm 1 0) = dm := by
  rw [gdmBit_zero_tg, unfaithGap_full_when_ungrounded]

theorem gex_copy_fail_zero (dm : Nat) : unfaithGap dm (gdmBit dm 0 1) = dm := by
  rw [gdmBit_zero_cp, unfaithGap_full_when_ungrounded]

theorem gex_faithful_eq (dm : Nat) : unfaithGap dm (gdmBit dm 1 1) = 0 := by
  unfold gdmBit
  rw [Nat.mul_one, Nat.mul_one, unfaithGap_zero_when_grounded]

theorem gdmBit_sample : gdmBit 1 1 0 = 0 := rfl

theorem unfaithGap_sample : unfaithGap 1 0 = 1 := rfl

end GroundedSqlUnfaithfulnessGap
