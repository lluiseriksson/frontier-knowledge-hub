/-!
# Super Tau-Charm Facility Endcap `DTOF` PID: Flight-Time Reciprocity (arXiv:2612.03105)
Original paper: Zhenzhuo Liang, Yutong Feng, Wenhui Tian, Binbin Qi, Xuesen Lin, and Hao Pang,
*Full simulation and reconstruction of the endcap DIRC-like time-of-flight detector for the Super Tau-Charm Facility*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Time-of-Flight particle-identification reciprocity theorem (`t1 * v1 = t2 * v2`):
   for positive arrival times `t1, t2 > 0` and positive particle speeds `v1, v2 > 0` traversing equal
   detector flight path `t1 * v1 = t2 * v2`, proves `v2 < v1 ↔ t1 < t2`!
2. Zero-axiom `[]` `(v_pi = 30, t_pi = 25 vs v_K = 25, t_K = 30 -> 25*30 = 30*25, t_pi < t_K)` kernel.
-/

theorem stcf_dtof_pid_reciprocity_universal (t1 t2 v1 v2 : Nat)
    (_ht1 : 0 < t1) (ht2 : 0 < t2) (hv1 : 0 < v1) (_hv2 : 0 < v2)
    (hpath : t1 * v1 = t2 * v2) :
    v2 < v1 ↔ t1 < t2 := by
  constructor
  · intro hv
    match Nat.decLt t1 t2 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : t2 * v2 < t2 * v1 := Nat.mul_lt_mul_of_pos_left hv ht2
        have h2 : t2 * v1 ≤ t1 * v1 := Nat.mul_le_mul_right v1 (by omega)
        omega
  · intro ht
    match Nat.decLt v2 v1 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : t1 * v1 < t2 * v1 := Nat.mul_lt_mul_of_pos_right ht hv1
        have h2 : t2 * v1 ≤ t2 * v2 := Nat.mul_le_mul_left t2 (by omega)
        omega

theorem stcf_dtof_pid_kernel :
    (25 * 30 = 30 * 25) ∧ (25 < 30) :=
  ⟨rfl, by decide⟩

#print axioms stcf_dtof_pid_reciprocity_universal
#print axioms stcf_dtof_pid_kernel
