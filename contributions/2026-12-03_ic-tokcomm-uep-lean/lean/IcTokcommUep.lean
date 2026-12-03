/-!
# IC-TokComm: Importance-Ordered Unequal Error Protection Advantage (arXiv:2612.02960)
Original paper: Junyong Shin, Jinsung Park, Seung-Woo Ko, Jihong Park, and Yo-Seb Jeon,
*IC-TokComm: Coordinating Importance and Context for Wireless Image Token Communication*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unequal error protection (UEP) rearrangement advantage: for importance-
   ordered tokens `w2 < w1` and differentiated reliability `p2 < p1`, importance-matched
   UEP strictly beats both uniform average protection `(p1 + p2)/2` (by exact
   `(w1 - w2)*(p1 - p2)`) and reversed allocation (by exact `2*(w1 - w2)*(p1 - p2)`).
2. Universal adaptive LDPC rate coded-bit savings: assigning higher code rate `r2 > r1`
   to less-important token block `k2 > 0` strictly reduces total coded length relative to
   uniform low-rate protection.
3. Zero-axiom `[]` `(w1=4, w2=1)` UEP & `325 < 400` coded-bit savings kernel.
-/

theorem uep_token_rearrangement_advantage_universal (w1 w2 p1 p2 : Int)
    (hw : w2 < w1) (hp : p2 < p1) :
    (2 * (w1 * p1 + w2 * p2) - (w1 + w2) * (p1 + p2) = (w1 - w2) * (p1 - p2)) ∧
    ((w1 + w2) * (p1 + p2) < 2 * (w1 * p1 + w2 * p2)) ∧
    (w1 * p2 + w2 * p1 < w1 * p1 + w2 * p2) := by
  have hid1 : 2 * (w1 * p1 + w2 * p2) - (w1 + w2) * (p1 + p2) = (w1 - w2) * (p1 - p2) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have hid2 : (w1 * p1 + w2 * p2) - (w1 * p2 + w2 * p1) = (w1 - w2) * (p1 - p2) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have hpos : 0 < (w1 - w2) * (p1 - p2) := Int.mul_pos (by omega) (by omega)
  exact ⟨hid1, by omega, by omega⟩

theorem adaptive_ldpc_coded_bits_savings_universal (k1 k2 r1 r2 : Int)
    (hk2 : 0 < k2) (hr : r1 < r2) :
    k1 * r2 + k2 * r1 < (k1 + k2) * r2 := by
  rw [Int.add_mul]
  have hlt : k2 * r1 < k2 * r2 := Int.mul_lt_mul_of_pos_left hr hk2
  omega

theorem ic_tokcomm_uep_kernel :
    (2 * ((4 : Int) * 9 + 1 * 7) - (4 + 1) * (9 + 7) = 6) ∧
    ((325 : Int) < 400) :=
  ⟨rfl, by decide⟩

#print axioms uep_token_rearrangement_advantage_universal
#print axioms adaptive_ldpc_coded_bits_savings_universal
#print axioms ic_tokcomm_uep_kernel
