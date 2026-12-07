namespace TemporalHomConnectedQuotients

def incidenceVertices (vH rSz : Nat) : Nat := vH + rSz

def incidenceEdges (eH covE : Nat) : Nat := eH + 2 * eH + covE

def totalCycleRank (eF vF cF : Nat) : Nat := eF + cF - vF

def degeneracyUpper (d : Nat) : Nat :=
  Nat.max 2 (d + 1)

def maxCycleSplits (d : Nat) : Nat := 2 * (2 ^ d - 1)

def forestTwBound (k : Nat) : Nat := 27 * k - 1

def starHeight2CqwBound : Nat := 2

def strictParity (rSz : Nat) : Bool := rSz % 2 == 0

def splitNegSubsetsCount : Nat := 3

def chain3StrictCount (s : Nat) : Nat := s * (s - 1) * (s - 2) / 6

def fence4WeightsValid : Bool :=
  1 + 5 == 3 + 3

def detectorConnectedValue : Nat := 1

def detectorSplitValue : Nat := 0

theorem incidence_vertices_add (vH rSz : Nat) :
    incidenceVertices vH rSz = vH + rSz := rfl

theorem incidence_edges_triple (eH covE : Nat) :
    incidenceEdges eH covE = 3 * eH + covE := by
  unfold incidenceEdges
  rw [Nat.two_mul, ← Nat.add_assoc]
  rw [Nat.succ_mul 2 eH, Nat.two_mul]

theorem incidence_edges_zero_cov (eH : Nat) :
    incidenceEdges eH 0 = 3 * eH := by
  rw [incidence_edges_triple, Nat.add_zero]

theorem forest_cycle_rank_zero (vF cF : Nat) (hEdge : cF <= vF) :
    totalCycleRank (vF - cF) vF cF = 0 := by
  unfold totalCycleRank
  rw [Nat.sub_add_cancel hEdge, Nat.sub_self]

theorem cycle_rank_nonneg (eF vF cF : Nat) :
    totalCycleRank eF vF cF >= 0 := Nat.zero_le _

theorem degeneracy_at_least_two (d : Nat) :
    2 <= degeneracyUpper d :=
  Nat.le_max_left 2 (d + 1)

theorem degeneracy_forest : degeneracyUpper 0 = 2 := rfl

theorem degeneracy_unicyclic : degeneracyUpper 1 = 2 := rfl

theorem degeneracy_two_cycles : degeneracyUpper 2 = 3 := rfl

theorem max_splits_zero : maxCycleSplits 0 = 0 := rfl

theorem max_splits_one : maxCycleSplits 1 = 2 := rfl

theorem max_splits_even (d : Nat) :
    maxCycleSplits d = 2 * (2 ^ d - 1) := rfl

theorem forest_tw_bound_one : forestTwBound 1 = 26 := rfl

theorem forest_tw_bound_monotone (k1 k2 : Nat) (h : k1 <= k2) :
    forestTwBound k1 <= forestTwBound k2 := by
  unfold forestTwBound
  exact Nat.sub_le_sub_right (Nat.mul_le_mul_left 27 h) 1

theorem forest_tw_ge_toadwidth (k : Nat) (hk : 1 <= k) :
    k <= forestTwBound k := by
  unfold forestTwBound
  have h1 : 27 * k = k + 26 * k := by
    rw [Nat.add_comm k (26 * k), ← Nat.succ_mul]
  rw [h1]
  have h26 : 1 <= 26 * k := Nat.le_trans (Nat.le_add_right 1 25) (Nat.mul_le_mul_left 26 hk)
  rw [Nat.add_sub_assoc h26]
  exact Nat.le_add_right k (26 * k - 1)

theorem chain3_at_3 : chain3StrictCount 3 = 1 := rfl

theorem fence4_weights_balanced : fence4WeightsValid = true := rfl

theorem detector_connected_unit : detectorConnectedValue = 1 := rfl

theorem detector_split_cancels : detectorSplitValue = 0 := rfl

theorem strict_parity_even_four : strictParity 4 = true := rfl

end TemporalHomConnectedQuotients
