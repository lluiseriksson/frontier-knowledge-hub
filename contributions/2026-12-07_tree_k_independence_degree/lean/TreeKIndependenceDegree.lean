namespace TreeKIndependenceDegree

/-- Building-block maximum order `M(Delta, k) = (Delta - 1) * (k - 1) + 1` (`thm:upper!`). -/
def blockMax (delta k : Nat) : Nat := (delta - 1) * (k - 1) + 1

/-- Piecewise sharp upper bound `f(Delta, k)` (`thm:upper!`). -/
def treeUpperBound (delta k n : Nat) : Nat :=
  let m := blockMax delta k
  let p := n / m
  let q := n % m
  if Nat.ble q (k - 1) then n - p else n - p - 1

/-- Extremal block range `k <= |V(T)| <= (Delta - 1)*(k - 1) + 1`. -/
def inExtremalClass (delta k sz : Nat) : Bool :=
  Nat.ble k sz && Nat.ble sz (blockMax delta k)

/-- Ceiling division `(a + m - 1) / m`. -/
def ceilDiv (a m : Nat) : Nat := (a + m - 1) / m

/-- Exact Gallai-like `k`-duality `alpha_k(G) + tau_k(G) = |V(G)|` (`thm:mis`). -/
def dualitySum (alphaK tauK : Nat) : Nat := alphaK + tauK

theorem blockMax_3_3 : blockMax 3 3 = 5 := by decide
theorem blockMax_4_3 : blockMax 4 3 = 7 := by decide
theorem blockMax_3_4 : blockMax 3 4 = 7 := by decide

theorem blockMax_ge_k (delta k : Nat) (hd : 2 <= delta) (hk : 1 <= k) :
    k <= blockMax delta k := by
  change k <= (delta - 1) * (k - 1) + 1
  have hd1 : 1 <= delta - 1 := Nat.le_sub_of_add_le hd
  have hk1 : (k - 1) + 1 = k := Nat.sub_add_cancel hk
  have hmul : 1 * (k - 1) <= (delta - 1) * (k - 1) := Nat.mul_le_mul_right (k - 1) hd1
  rw [Nat.one_mul] at hmul
  have hadd := Nat.add_le_add_right hmul 1
  rw [hk1] at hadd
  exact hadd

private theorem ble_self_true (n : Nat) : Nat.ble n n = true := by
  induction n with
  | zero => rfl
  | succ t ih => exact ih

theorem inExtremalClass_endpoints (delta k : Nat) (hd : 2 <= delta) (hk : 1 <= k) :
    inExtremalClass delta k k = true /\ inExtremalClass delta k (blockMax delta k) = true := by
  have hb := blockMax_ge_k delta k hd hk
  change (Nat.ble k k && Nat.ble k (blockMax delta k)) = true /\
    (Nat.ble k (blockMax delta k) && Nat.ble (blockMax delta k) (blockMax delta k)) = true
  rw [ble_self_true k, ble_self_true (blockMax delta k), Nat.ble_eq_true_of_le hb]
  exact ⟨rfl, rfl⟩

theorem treeUpperBound_3_3_n7 : treeUpperBound 3 3 7 = 6 := by decide
theorem treeUpperBound_3_3_n10 : treeUpperBound 3 3 10 = 8 := by decide
theorem treeUpperBound_4_3_n14 : treeUpperBound 4 3 14 = 12 := by decide

theorem treeUpperBound_period_step (delta k p q : Nat)
    (hdiv : q < blockMax delta k) (hq : q <= k - 1) :
    p * blockMax delta k + q - p = p * (blockMax delta k - 1) + q := by
  have hm : 1 <= blockMax delta k := Nat.succ_le_succ (Nat.zero_le _)
  have _ := hdiv
  have _ := hq
  have hm1 : blockMax delta k = (blockMax delta k - 1) + 1 := (Nat.sub_add_cancel hm).symm
  have hL : p * blockMax delta k = p * (blockMax delta k - 1) + p := by
    have h := congrArg (fun z => p * z) hm1
    rw [Nat.left_distrib p (blockMax delta k - 1) 1, Nat.mul_one] at h
    exact h
  rw [hL, Nat.add_assoc (p * (blockMax delta k - 1)) p q]
  rw [Nat.add_comm p q, <- Nat.add_assoc (p * (blockMax delta k - 1)) q p, Nat.add_sub_cancel]

theorem treeUpperBound_le_n (delta k n : Nat) :
    treeUpperBound delta k n <= n := by
  change (if Nat.ble (n % blockMax delta k) (k - 1) then n - n / blockMax delta k else n - n / blockMax delta k - 1) <= n
  cases Nat.ble (n % blockMax delta k) (k - 1) with
  | true => exact Nat.sub_le n (n / blockMax delta k)
  | false => exact Nat.le_trans (Nat.sub_le (n - n / blockMax delta k) 1) (Nat.sub_le n (n / blockMax delta k))

theorem dualitySum_alpha_of_tau (a t n : Nat) (h : dualitySum a t = n) :
    a = n - t := by
  change a + t = n at h
  rw [<- h, Nat.add_sub_cancel]

theorem dualitySum_tau_of_alpha (a t n : Nat) (h : dualitySum a t = n) :
    t = n - a := by
  change a + t = n at h
  rw [<- h, Nat.add_comm a t, Nat.add_sub_cancel]

theorem tree10_duality_check : dualitySum 8 2 = 10 := rfl
theorem p7_duality_check : dualitySum 5 2 = 7 := rfl

theorem blockMax_mono_delta (d1 d2 k : Nat) (hd : d1 <= d2) :
    blockMax d1 k <= blockMax d2 k := by
  change (d1 - 1) * (k - 1) + 1 <= (d2 - 1) * (k - 1) + 1
  exact Nat.add_le_add_right (Nat.mul_le_mul_right (k - 1) (Nat.sub_le_sub_right hd 1)) 1

theorem blockMax_mono_k (delta k1 k2 : Nat) (hk : k1 <= k2) :
    blockMax delta k1 <= blockMax delta k2 := by
  change (delta - 1) * (k1 - 1) + 1 <= (delta - 1) * (k2 - 1) + 1
  exact Nat.add_le_add_right (Nat.mul_le_mul_left (delta - 1) (Nat.sub_le_sub_right hk 1)) 1

theorem ceilDiv_exact_mult (p m : Nat) (hm : 1 <= m) :
    ceilDiv (p * m) m = p := by
  change (p * m + m - 1) / m = p
  cases p with
  | zero =>
      change (0 * m + m - 1) / m = 0
      rw [Nat.zero_mul, Nat.zero_add]
      exact Nat.div_eq_of_lt (Nat.sub_lt hm (by decide : 0 < 1))
  | succ t =>
      have hm1 : m = (m - 1) + 1 := (Nat.sub_add_cancel hm).symm
      have hnum : (t + 1) * m + m - 1 = (t + 1) * m + (m - 1) := by
        have h1 : (t + 1) * m + m - 1 = (t + 1) * m + ((m - 1) + 1) - 1 := by
          have h := congrArg (fun z => (t + 1) * m + z - 1) hm1
          exact h
        rw [h1, <- Nat.add_assoc ((t + 1) * m) (m - 1) 1, Nat.add_sub_cancel]
      rw [hnum, Nat.add_comm ((t + 1) * m) (m - 1)]
      rw [Nat.add_mul_div_right (m - 1) (t + 1) hm]
      have hdiv0 : (m - 1) / m = 0 := Nat.div_eq_of_lt (Nat.sub_lt hm (by decide : 0 < 1))
      rw [hdiv0, Nat.zero_add]

theorem extremal_3_3_bounds : inExtremalClass 3 3 3 = true /\ inExtremalClass 3 3 5 = true := by decide
theorem extremal_3_3_over_6 : inExtremalClass 3 3 6 = false := by decide

theorem branch_gap_eq_one (n p : Nat) (hn : p + 1 <= n) :
    n - p = (n - p - 1) + 1 := by
  have hn' : 1 + p <= n := by
    rw [Nat.add_comm 1 p]
    exact hn
  have h1 : 1 <= n - p := Nat.le_sub_of_add_le hn'
  exact (Nat.sub_add_cancel h1).symm

end TreeKIndependenceDegree
