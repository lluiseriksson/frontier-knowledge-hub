namespace CharpContinuedFractionsGaps

/-- Gap `e_k = n_{k+1} - n_k - 1` (`thm:mean-gap`). -/
def gapVal (nCurr nNext : Nat) : Nat := nNext - nCurr - 1

/-- Power `p^k` (`coro:power-of-p`). -/
def powNat (p : Nat) : Nat -> Nat
  | 0 => 1
  | k + 1 => p * powNat p k

/-- Exact power-of-`p` word gap `e_k = (p - 1) * p^k - 1` when `p >= 2`. -/
def powGap (p k : Nat) : Nat := (p - 1) * powNat p k - 1

/-- Total gap sum `sum_{k=0}^{M-1} powGap p k`. -/
def sumPowGaps (p : Nat) : Nat -> Nat
  | 0 => 0
  | m + 1 => sumPowGaps p m + powGap p m

/-- Closed-form gap sum `p^M - 1 - M`. -/
def closedPowGapSum (p m : Nat) : Nat := powNat p m - 1 - m

/-- Prime-to-`p` part `varphi_p(n)` removing factors of `p` (`thm:arithmetic-gap`). -/
def phiP (p n : Nat) : Nat :=
  let rec loop : Nat -> Nat -> Nat
    | 0, x => x
    | fuel + 1, x =>
        if x == 0 then 0
        else if x % p == 0 then loop fuel (x / p)
        else x
  loop n n

theorem powNat_zero (p : Nat) : powNat p 0 = 1 := rfl
theorem powNat_one (p : Nat) : powNat p 1 = p := Nat.mul_one p

theorem powNat_pos (p k : Nat) (hp : 1 <= p) : 1 <= powNat p k := by
  induction k with
  | zero => exact Nat.le_refl 1
  | succ t ih =>
      change 1 <= p * powNat p t
      exact Nat.mul_le_mul hp ih

theorem powNat_add (p a b : Nat) : powNat p (a + b) = powNat p a * powNat p b := by
  induction b with
  | zero =>
      change powNat p (a + 0) = powNat p a * 1
      rw [Nat.add_zero, Nat.mul_one]
  | succ k ih =>
      rw [Nat.add_succ]
      change p * powNat p (a + k) = powNat p a * (p * powNat p k)
      rw [ih, Nat.mul_left_comm]

theorem gapVal_pow (p k : Nat) (hp : 2 <= p) :
    gapVal (powNat p k) (powNat p (k + 1)) = powGap p k := by
  change powNat p (k + 1) - powNat p k - 1 = (p - 1) * powNat p k - 1
  have hp1 : 1 <= p := Nat.le_trans (by decide : 1 <= 2) hp
  have hpDec : p = (p - 1) + 1 := (Nat.sub_add_cancel hp1).symm
  have hmul : p * powNat p k = (p - 1) * powNat p k + powNat p k := by
    have h1 := congrArg (fun z => z * powNat p k) hpDec
    rw [Nat.right_distrib (p - 1) 1 (powNat p k), Nat.one_mul] at h1
    exact h1
  change p * powNat p k - powNat p k - 1 = (p - 1) * powNat p k - 1
  rw [hmul, Nat.add_sub_cancel]

theorem powGap_succ_add_one (p k : Nat) (hp : 2 <= p) :
    powGap p k + 1 = (p - 1) * powNat p k := by
  have hp1 : 1 <= p := Nat.le_trans (by decide : 1 <= 2) hp
  have hps : 1 <= p - 1 := Nat.le_sub_of_add_le hp
  have hk : 1 <= powNat p k := powNat_pos p k hp1
  have hprod : 1 <= (p - 1) * powNat p k := Nat.mul_le_mul hps hk
  exact Nat.sub_add_cancel hprod

theorem powNat_sub_ge_succ (p m : Nat) (hp : 2 <= p) : m + 1 <= powNat p m := by
  induction m with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
      change k + 2 <= p * powNat p k
      have hmul : p * (k + 1) <= p * powNat p k := Nat.mul_le_mul_left p ih
      have h2 : 2 * (k + 1) <= p * (k + 1) := Nat.mul_le_mul_right (k + 1) hp
      have hk : k + 2 <= 2 * (k + 1) := by
        rw [Nat.two_mul (k + 1)]
        exact Nat.add_le_add_left (Nat.succ_le_succ (Nat.zero_le k)) (k + 1)
      exact Nat.le_trans hk (Nat.le_trans h2 hmul)

theorem sumPowGaps_eq_closed (p m : Nat) (hp : 2 <= p) :
    sumPowGaps p m = closedPowGapSum p m := by
  induction m with
  | zero => rfl
  | succ k ih =>
      change sumPowGaps p k + powGap p k = powNat p (k + 1) - 1 - (k + 1)
      rw [ih]
      change (powNat p k - 1 - k) + ((p - 1) * powNat p k - 1) = p * powNat p k - 1 - (k + 1)
      have hp1 : 1 <= p := Nat.le_trans (by decide : 1 <= 2) hp
      have hps : 1 <= p - 1 := Nat.le_sub_of_add_le hp
      have hpowk : k + 1 <= powNat p k := powNat_sub_ge_succ p k hp
      have h1pow : 1 <= powNat p k := Nat.le_trans (Nat.succ_le_succ (Nat.zero_le k)) hpowk
      have hk1 : k <= powNat p k - 1 := Nat.le_sub_of_add_le hpowk
      have hprod : 1 <= (p - 1) * powNat p k := Nat.mul_le_mul hps h1pow
      have hstep1 : (powNat p k - 1 - k) + k + 1 = powNat p k := by
        rw [Nat.sub_add_cancel hk1, Nat.sub_add_cancel h1pow]
      have hpDec : p = (p - 1) + 1 := (Nat.sub_add_cancel hp1).symm
      have hmul : p * powNat p k = (p - 1) * powNat p k + powNat p k := by
        have h := congrArg (fun z => z * powNat p k) hpDec
        rw [Nat.right_distrib (p - 1) 1 (powNat p k), Nat.one_mul] at h
        exact h
      have hLHS : ((powNat p k - 1 - k) + ((p - 1) * powNat p k - 1)) + 1 + (k + 1) =
          p * powNat p k := by
        have hs2 : ((p - 1) * powNat p k - 1) + 1 = (p - 1) * powNat p k := Nat.sub_add_cancel hprod
        rw [Nat.add_assoc ((powNat p k - 1 - k) + ((p - 1) * powNat p k - 1)) 1 (k + 1)]
        rw [Nat.add_comm 1 (k + 1), <- Nat.add_assoc ((powNat p k - 1 - k) + ((p - 1) * powNat p k - 1)) (k + 1) 1]
        have hswap : (powNat p k - 1 - k) + ((p - 1) * powNat p k - 1) + (k + 1) =
            ((powNat p k - 1 - k) + (k + 1)) + ((p - 1) * powNat p k - 1) := by
          rw [Nat.add_assoc (powNat p k - 1 - k) ((p - 1) * powNat p k - 1) (k + 1)]
          rw [Nat.add_comm ((p - 1) * powNat p k - 1) (k + 1)]
          rw [<- Nat.add_assoc (powNat p k - 1 - k) (k + 1) ((p - 1) * powNat p k - 1)]
        rw [hswap]
        have hsub1 : (powNat p k - 1 - k) + (k + 1) = powNat p k := by
          rw [<- Nat.add_assoc (powNat p k - 1 - k) k 1]
          exact hstep1
        rw [hsub1, Nat.add_assoc (powNat p k) ((p - 1) * powNat p k - 1) 1, hs2, hmul]
        exact Nat.add_comm (powNat p k) ((p - 1) * powNat p k)
      have hsubA : (powNat p k - 1 - k) + ((p - 1) * powNat p k - 1) + 1 =
          p * powNat p k - (k + 1) := by
        rw [<- hLHS, Nat.add_sub_cancel]
      have hfinal : p * powNat p k - 1 - (k + 1) = p * powNat p k - (k + 1) - 1 :=
        Nat.sub_right_comm (p * powNat p k) 1 (k + 1)
      rw [hfinal, <- hsubA, Nat.add_sub_cancel]

theorem sumPowGaps_p2_M5 : sumPowGaps 2 5 = 26 := by decide
theorem sumPowGaps_p3_M4 : sumPowGaps 3 4 = 76 := by decide

theorem phiP_p2_on_pow : phiP 2 8 = 1 /\ phiP 2 24 = 3 := by decide
theorem phiP_p3_on_pow : phiP 3 18 = 2 /\ phiP 3 54 = 2 := by decide

theorem arithGap_p2_const : phiP 2 (powGap 2 3 + 1) = 1 := by decide
theorem arithGap_p3_const : phiP 3 (powGap 3 3 + 1) = 2 := by decide

theorem arithGap_p5_const : phiP 5 (powGap 5 2 + 1) = 4 := by decide

theorem meanGap_diverges_witness_2 : 4 * 6 < sumPowGaps 2 6 := by decide
theorem meanGap_diverges_witness_3 : 10 * 5 < sumPowGaps 3 5 := by decide

theorem powNat_mono_k (p a b : Nat) (hp : 1 <= p) (hab : a <= b) :
    powNat p a <= powNat p b := by
  induction b with
  | zero =>
      have ha : a = 0 := Nat.eq_zero_of_le_zero hab
      rw [ha]
      exact Nat.le_refl 1
  | succ k ih =>
      cases Nat.eq_or_lt_of_le hab with
      | inl heq =>
          rw [heq]
          exact Nat.le_refl (powNat p (k + 1))
      | inr hlt =>
          have hk : a <= k := Nat.le_of_lt_succ hlt
          have hstep : powNat p k <= p * powNat p k := by
            have h := Nat.mul_le_mul_right (powNat p k) hp
            rw [Nat.one_mul] at h
            exact h
          exact Nat.le_trans (ih hk) hstep

theorem gap_constant_word_sum (M : Nat) : M * 1 = M := Nat.mul_one M

theorem gapVal_nonneg_step (a : Nat) : gapVal a (a + 1) = 0 := by
  change (a + 1) - a - 1 = 0
  rw [Nat.add_comm a 1, Nat.add_sub_cancel]

end CharpContinuedFractionsGaps
