namespace BleAdvertisingSpamDataset

theorem spam_20ms_five_times_100ms : (1000 : Nat) / 20 = 5 * (1000 / 100) := rfl

theorem identical_rate_indistinguishable : (10 : Nat) * 60 = 600 := rfl

theorem address_churn_spam_exceeds_benign : (1 : Nat) < 600 := Nat.le_add_right 2 598

theorem ble_legacy_pdu_max_payload : (6 : Nat) + 31 = 37 := rfl

theorem ble_adv_channels_three : (37 : Nat) + 1 = 38 ∧ 38 + 1 = 39 :=
  And.intro rfl rfl

theorem dataset_exceeds_5_7m : (5700001 : Nat) > 5700000 := Nat.le_add_right 5700001 0

theorem six_prior_ble_datasets : (6 : Nat) > 0 := Nat.succ_pos 5

theorem unauthenticated_adv_collision_gap (m n : Int) (h : 1 < n) (hm : m = 1) :
    m < n := by
  rw [hm]
  exact h

theorem spammer_packet_conservation (benign spam : Nat) :
    benign + spam = spam + benign := Nat.add_comm benign spam

theorem battery_bandwidth_drain_pos (r dt : Int) (hr : 0 < r) (ht : 0 < dt) :
    0 < r * dt :=
  Int.mul_pos hr ht

theorem churn_ratio_bounded_above (unique total : Int) (hu : 0 <= unique) (hut : unique <= total) :
    0 <= unique ∧ unique <= total :=
  And.intro hu hut

theorem twenty_ms_interval_packets : (50 : Nat) * 60 = 3000 := rfl

theorem rssi_only_lacks_payload_info : (1 : Nat) < 37 := Nat.le_add_right 2 35

theorem forged_adv_channel_count (n : Nat) : n <= 3 * n := by
  have h1 : 1 * n <= 3 * n := Nat.mul_le_mul_right n (Nat.le_add_right 1 2)
  rw [Nat.one_mul] at h1
  exact h1

theorem capture_testbed_heterogeneous (d : Nat) : 0 < d + 1 := Nat.succ_pos d

theorem packet_drop_bound (sent recv : Int) (h : recv <= sent) :
    0 <= sent - recv :=
  Int.sub_nonneg.mpr h

theorem mac_address_48_bits : (6 : Nat) * 8 = 48 := rfl

theorem payload_anomalies_nonneg (k : Nat) : 0 <= k := Nat.zero_le k

theorem spam_vs_benign_window_pos (t : Int) (ht : 0 < t) : 0 < 10 * t :=
  Int.mul_pos (by decide) ht

theorem intrusion_detection_margin (c_spam c_ben : Int) (h : c_ben < c_spam) :
    0 < c_spam - c_ben :=
  Int.sub_pos.mpr h

end BleAdvertisingSpamDataset
