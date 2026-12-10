namespace SpikingMulticompartmentFusion

theorem lsa_matrix_assoc_scalar (q k v : Int) :
    q * (k * v) = (q * k) * v :=
  (Int.mul_assoc q k v).symm

theorem spike_quant_range_bound (q m : Int) (h0 : 0 <= q) (hm : q <= m) :
    0 <= q ∧ q <= m :=
  ⟨h0, hm⟩

theorem clip_nonneg_monotone (x y : Int) (hx : 0 <= x) (hxy : x <= y) :
    0 <= y :=
  Int.le_trans hx hxy

theorem softmax_column_total_frames (r1 r2 r3 : Int)
    (h1 : r1 = 1) (h2 : r2 = 1) (h3 : r3 = 1) :
    r1 + r2 + r3 = 3 := by
  rw [h1, h2, h3]
  rfl

theorem residual_skip_connection_delta (x d : Int) :
    (x + d) - x = d := by
  rw [Int.add_comm, Int.add_sub_cancel]

theorem multimodal_concat_dim (dl da dv : Nat) :
    dl + da + dv = dl + (da + dv) :=
  Nat.add_assoc dl da dv

theorem spiking_gain_gamma_nonneg (g ktv : Int) (hg : 0 <= g) (hk : 0 <= ktv) :
    0 <= g * ktv :=
  Int.mul_nonneg hg hk

theorem compartment_apical_basal_soma (a b s : Int) :
    a + b + s = s + (a + b) :=
  Int.add_comm (a + b) s

theorem linear_attention_complexity_linear (t d : Nat) (ht : 1 <= t) (hd : 1 <= d) :
    1 <= t * d :=
  Nat.mul_pos ht hd

theorem spike_step_granularity_pos (m : Int) (hm : 1 <= m) :
    0 < m :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hm

theorem membrane_potential_threshold (v th : Int) (h : th <= v) :
    0 <= v - th :=
  Int.sub_nonneg_of_le h

theorem modality_weight_simplex (w1 w2 w3 : Int)
    (h1 : 0 <= w1) (h2 : 0 <= w2) (h3 : 0 <= w3) :
    0 <= w1 + w2 + w3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem temporal_step_shift (t : Nat) :
    t + 1 - 1 = t :=
  Nat.add_sub_cancel t 1

theorem batch_tensor_count_pos (b t : Nat) (hb : 1 <= b) (ht : 1 <= t) :
    1 <= b * t :=
  Nat.mul_pos hb ht

theorem conv_1d_symmetric_pad (k1 k2 : Nat) :
    k1 + k2 = k2 + k1 :=
  Nat.add_comm k1 k2

theorem cross_attention_inner_prod (x y : Int) (h : x = y) :
    x - y = 0 := by
  rw [h, Int.sub_self]

theorem normalization_denom_pos (d : Int) (hd : 1 <= d) :
    0 < d :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hd

theorem quantization_sixteen_levels : (16 : Nat) * 1 = 16 := rfl

theorem sentiment_polarity_interval : (-1 : Int) + 1 = 0 := rfl

theorem silent_neuron_zero_spike : (0 : Int) * 1 = 0 := rfl

end SpikingMulticompartmentFusion
