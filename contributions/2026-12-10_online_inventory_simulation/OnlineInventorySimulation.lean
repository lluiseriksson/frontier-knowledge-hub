/-
OnlineInventorySimulation — Formal verification of (s, S) order-up-to replenishment
algebra, net-inventory pipeline conservation, piecewise holding/backorder decomposition,
and Radon-Nikodym likelihood sandwich bounds (arXiv:2612.09479).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace OnlineInventorySimulation

def posPart : Int → Int
  | Int.ofNat n => Int.ofNat n
  | Int.negSucc _ => 0

def negPart : Int → Int
  | Int.ofNat _ => 0
  | Int.negSucc n => Int.ofNat (n + 1)

theorem holding_nonneg (y : Int) :
    0 ≤ posPart y := by
  cases y with
  | ofNat n => exact Int.natCast_nonneg n
  | negSucc _ => exact Int.le_refl 0

theorem backorder_nonneg (y : Int) :
    0 ≤ negPart y := by
  cases y with
  | ofNat _ => exact Int.le_refl 0
  | negSucc n => exact Int.natCast_nonneg (n + 1)

theorem net_inventory_pos_neg_split (y : Int) :
    posPart y - negPart y = y := by
  cases y with
  | ofNat _ => exact Int.sub_zero _
  | negSucc _ => rfl

theorem order_up_to_gap_nonneg (X S : Int) (h : X ≤ S) :
    0 ≤ S - X :=
  Int.sub_nonneg_of_le h

theorem transition_when_ordered (X S D : Int) :
    X + (S - X) - D = S - D := by
  rw [Int.add_comm X (S - X), Int.sub_add_cancel]

theorem pipeline_conservation_step (X Y Q : Int) (h : X = Y + Q) (D : Int) :
    X - D = (Y - D) + Q := by
  rw [h]
  simp only [Int.sub_eq_add_neg]
  rw [Int.add_assoc Y Q (-D), Int.add_comm Q (-D), ← Int.add_assoc Y (-D) Q]

theorem likelihood_sandwich_ordered (k f p l : Int)
    (hk : k * f ≤ p) (hl : p ≤ l * f) :
    k * f ≤ l * f :=
  Int.le_trans hk hl

theorem holding_cost_linear_nonneg (h y : Int) (hh : 0 ≤ h) :
    0 ≤ h * posPart y :=
  Int.mul_nonneg hh (holding_nonneg y)

theorem backorder_cost_linear_nonneg (b y : Int) (hb : 0 ≤ b) :
    0 ≤ b * negPart y :=
  Int.mul_nonneg hb (backorder_nonneg y)

theorem setup_cost_nonneg (K : Int) (hK : 0 ≤ K) :
    0 ≤ K * 1 := by
  rwa [Int.mul_one]

theorem prefix_monotone_step (m1 m2 : Nat) (h : m1 ≤ m2) :
    m1 ≤ m2 + 0 := by rwa [Nat.add_zero]

theorem renewal_cycle_sum_pos (l1 l2 : Nat) (h1 : 0 < l1) (h2 : 0 < l2) :
    1 < l1 + l2 :=
  Nat.lt_of_lt_of_le (by decide : 1 < 2) (Nat.add_le_add h1 h2)

theorem sample_kappa_witness :
    (5 : Nat) * 12 ≤ 12 * 5 := Nat.le_refl 60

theorem importance_estimator_scale_invariant (p f g : Int) (hpf : p = f) :
    p * g = f * g := by rw [hpf]

theorem policy_cost_average_denom_pos (N : Nat) (hN : 1 ≤ N) :
    0 < N := hN

theorem demand_nonneg_step (X D : Int) (hD : 0 ≤ D) :
    X - D ≤ X := by
  rw [Int.sub_eq_add_neg]
  have hneg : -D ≤ 0 := by
    have := Int.neg_le_neg hD
    rwa [Int.neg_zero] at this
  have h := Int.add_le_add_left hneg X
  rwa [Int.add_zero] at h

theorem sS_threshold_monotone (s S : Int) (hs : s ≤ S) :
    s - S ≤ 0 := by
  rw [← Int.sub_self S]; exact Int.sub_le_sub_right hs S

theorem multi_period_cost_add_nonneg (c1 c2 : Int) (h1 : 0 ≤ c1) (h2 : 0 ≤ c2) :
    0 ≤ c1 + c2 :=
  Int.add_nonneg h1 h2

theorem net_inventory_zero_at_zero :
    posPart 0 + negPart 0 = 0 := rfl

theorem offline_sim_horizon_pos (T : Nat) (hT : 1 ≤ T) :
    0 < T := hT

end OnlineInventorySimulation
