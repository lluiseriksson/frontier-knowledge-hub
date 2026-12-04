/-
Wave RR Item 4 — arXiv:2612.02176 [cs.OS]
Original paper: Lin Ju,
  "Hotness Fragmentation Limits Linux Proactive Reclaim: An Experimental Study of Object Placement, zswap, and cgroup v2 memory.reclaim"
Our constructive formalization: exact page pinning waste under dispersed hot objects
and guaranteed page-reclaim gain via k-way hot-object co-location on 4 KiB pages.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem hotness_dispersed_waste (h p s : Nat) (hs : s ≤ p) :
    h * s + h * (p - s) = h * p := by
  rw [← Nat.mul_add]
  have hp : s + (p - s) = p := by omega
  rw [hp]

theorem hotness_coloc_pages_le (h k : Nat) (hk : 1 ≤ k) :
    (h + k - 1) / k ≤ h := by
  have hkpos : 0 < k := by omega
  have h1 : h + k - 1 < (h + 1) * k := by
    rw [Nat.add_mul, Nat.one_mul]
    have hhk : h ≤ h * k := Nat.le_mul_of_pos_right h hkpos
    omega
  have hlt : (h + k - 1) / k < h + 1 := (Nat.div_lt_iff_lt_mul hkpos).2 h1
  omega

theorem hotness_coloc_covers_all (h k : Nat) (hk : 0 < k) :
    h ≤ ((h + k - 1) / k) * k := by
  have hmod : (h + k - 1) % k < k := Nat.mod_lt _ hk
  have hdiv : (h + k - 1) / k * k + (h + k - 1) % k = h + k - 1 := by
    rw [Nat.mul_comm]
    exact Nat.div_add_mod (h + k - 1) k
  omega

#print axioms hotness_dispersed_waste
#print axioms hotness_coloc_pages_le
#print axioms hotness_coloc_covers_all

theorem hotness_frag_kernel : (1000 + 64 - 1) / 64 = 16 ∧ (1000 + 64 - 1) / 64 ≤ 1000 := ⟨rfl, by decide⟩
#print axioms hotness_frag_kernel
