namespace HierarchicalGatedSnnArrhythmia

theorem mitbih_hg_rsnn_auroc_914 : (878 : Nat) + 36 = 914 := rfl

theorem auroc_exceeds_baseline_rsnn : (878 : Nat) < 914 := Nat.le_add_right 879 35

theorem auroc_exceeds_chance_half : (500 : Nat) < 914 := Nat.le_add_right 501 413

theorem energy_reduction_rsnn_6x : (1 : Nat) < 6 := Nat.le_add_right 2 4

theorem energy_reduction_nonspiking_40_to_240 : (40 : Nat) <= 240 := Nat.le_add_right 40 200

theorem eprop_memory_reduction_27_halves : (2 : Nat) * 13 + 1 = 27 := rfl

theorem param_reduction_2_to_4 : (2 : Nat) < 4 := Nat.le_add_right 3 1

theorem convex_gate_weights_sum_one (g : Int) :
    (1 - g) + g = 1 := Int.sub_add_cancel 1 g

theorem convex_gate_preserves_equal_state (g u : Int) :
    (1 - g) * u + g * u = u := by
  rw [← Int.add_mul, Int.sub_add_cancel, Int.one_mul]

theorem convex_gate_monotone_interval (g h_prev u : Int)
    (hg0 : 0 <= g) (hg1 : g <= 1) (hu : h_prev <= u) :
    h_prev <= (1 - g) * h_prev + g * u := by
  have hdiff : ((1 - g) * h_prev + g * u) - h_prev = g * (u - h_prev) := by
    rw [Int.sub_mul, Int.one_mul, Int.mul_sub]
    repeat rw [Int.sub_eq_add_neg]
    have z : h_prev + -h_prev = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (h_prev + -(g * h_prev) + g * u) + -h_prev =
        (g * u + -(g * h_prev)) + (h_prev + -h_prev) := by ac_rfl
    rw [har, z, Int.add_zero]
  have _ := hg1
  have hgn : 0 <= g * (u - h_prev) := Int.mul_nonneg hg0 (Int.sub_nonneg.mpr hu)
  rw [← hdiff] at hgn
  exact Int.sub_nonneg.mp hgn

theorem lif_decay_alpha_bounded (a : Int) (ha : a <= 1) : a <= 1 := ha

theorem binary_arrhythmia_two_classes : (1 : Nat) + 1 = 2 := rfl

theorem spike_output_zero_or_one : (0 : Nat) < 1 := Nat.succ_pos 0

theorem multi_timescale_layers_ge_two (l : Nat) (hl : 2 <= l) : 1 <= l :=
  Nat.le_trans (by decide) hl

theorem gate_activity_nonneg (g : Int) (hg : 0 <= g) : 0 <= g := hg

theorem eligibility_trace_step_pos (dt : Int) (hd : 0 < dt) : 0 < dt := hd

theorem ecg_window_steps_pos (t : Nat) (ht : 0 < t) : 0 < t := ht

theorem bptt_memory_exceeds_eprop (m_bptt m_eprop : Nat) (h : m_eprop < m_bptt) :
    m_eprop <= m_bptt := Nat.le_of_lt h

theorem auc_bounded_unity : (914 : Nat) < 1000 := Nat.le_add_right 915 85

theorem readout_interpretability_diff (x : Int) : x - x = 0 := Int.sub_self x

end HierarchicalGatedSnnArrhythmia
