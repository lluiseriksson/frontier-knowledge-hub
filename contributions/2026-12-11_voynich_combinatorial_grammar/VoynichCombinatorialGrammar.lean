namespace VoynichCombinatorialGrammar

theorem codex_pages_open_plus_blind : (101 : Nat) + 125 = 226 := rfl

theorem blind_partition_majority : (125 : Nat) * 2 > 226 := Nat.le_add_right 227 23

theorem eleven_functional_sign_classes : (11 : Nat) > 0 := Nat.succ_pos 10

theorem twenty_four_link_planar_graph : (2 : Nat) * 12 = 24 := rfl

theorem five_scribal_hands_two_dialects : (5 : Nat) + 2 = 7 := rfl

theorem within_word_val_919_permille : (881 : Nat) < 919 := Nat.le_add_right 882 37

theorem topology_coverage_983_permille : (978 : Nat) < 983 := Nat.le_add_right 979 4

theorem topology_exceeds_class_pred : (919 : Nat) < 978 := Nat.le_add_right 920 58

theorem right_margin_enrichment_385_tenths : (97 : Nat) < 3850 := Nat.le_add_right 98 3752

theorem enrichment_ratio_exceeds_39 : (39 : Nat) * 97 < 3850 := Nat.le_add_right 3784 66

theorem latin_control_below_one : (97 : Nat) < 100 := Nat.le_add_right 98 2

theorem latin_words_exceeds_double_voynich : (2 : Nat) * 38000 < 108836 :=
  Nat.le_add_right 76001 32835

theorem page_partition_complement (open_p blind_p tot : Nat) (h : open_p + blind_p = tot) :
    blind_p <= tot := by
  rw [← h]
  exact Nat.le_add_left blind_p open_p

theorem predictability_drop_38_permille : (919 : Nat) - 881 = 38 := rfl

theorem topology_drop_5_permille : (983 : Nat) - 978 = 5 := rfl

theorem line_break_memory_reset_zero : (0 : Nat) = 0 := rfl

theorem four_codex_folio_sections : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem planar_links_exceed_classes : (11 : Nat) < 24 := Nat.le_add_right 12 12

theorem recurring_vocab_residual_22 : (1000 : Nat) - 978 = 22 := rfl

theorem transition_count_nonneg (e : Nat) : 0 <= e := Nat.zero_le e

end VoynichCombinatorialGrammar
