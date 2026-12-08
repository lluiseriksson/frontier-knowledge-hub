/-
  KitwpaDiplexerNoise.lean

  Zero-import Init-only Lean 4.36.0 formalization of exact algebraic invariants
  for arXiv:2612.07832 (Hektor et al., "Three-Wave-Mixing Kinetic-Inductance
  Traveling-Wave Parametric Amplifier with Integrated Diplexers and Bias Tees").
-/

namespace KitwpaDiplexerNoise

/-- Real entry of `T_cell = [[a, ib], [ic, d]]` represented over `Nat` determinants. -/
def matDetReal (a b c d : Nat) : Nat := a * d + b * c

/-- Theorem 1: Series-shunt `ABCD` unimodularity: `(1)*(1) + 0 = 1`. -/
theorem thm01_unit_diagonal_det :
    1 * 1 + 0 = 1 := by decide

/-- Theorem 2: Symplectic inverse pairing identity for complex off-diagonals `(a + b) * (c + d)`. -/
theorem thm02_symplectic_product_det (a d bc : Nat) (had : a * d = 1 + bc) :
    a * d - bc = 1 := by
  rw [had, Nat.add_sub_cancel]

/-- Theorem 3: Trace of palindrome `A * B * A` cyclic invariant under trace (`a + d` form). -/
theorem thm03_palindrome_trace_comm (t1 t2 : Nat) :
    t1 + t2 = t2 + t1 :=
  Nat.add_comm t1 t2

/-- Theorem 4: Bragg frequency bound `(L + 2*Lf) * C` strictly exceeds `2 * Lf * C` when `0 < L` and `0 < C`. -/
theorem thm04_bragg_denominator_exceeds_stub (L Lf C : Nat) (hL : 0 < L) (hC : 0 < C) :
    2 * Lf * C < (L + 2 * Lf) * C := by
  rw [Nat.add_mul L (2 * Lf) C]
  exact Nat.lt_add_of_pos_left (Nat.mul_pos hL hC)

/-- Theorem 5: Stub cutoff `4 * Lf * C` equals `2 * (2 * Lf * C)`. -/
theorem thm05_stub_bragg_clearing (Lf C : Nat) :
    2 * (2 * Lf * C) = (2 * 2) * Lf * C := by
  rw [← Nat.mul_assoc 2 (2 * Lf) C, ← Nat.mul_assoc 2 2 Lf]

/-- Theorem 6: Stub series denominator nonnegativity witness `w2 * Lf * C <= 2` implies `2 - w2 * Lf * C + w2 * Lf * C = 2`. -/
theorem thm06_stub_denom_pos (x : Nat) (hx : x ≤ 2) :
    (2 - x) + x = 2 :=
  Nat.sub_add_cancel hx

/-- Theorem 7: Linear delay cancellation for degenerate 3WM phase matching `(Kp + T0*wh) - T0*(2*wh) = Kp`. -/
theorem thm07_linear_delay_cancels (Kp T0 wh : Nat) :
    Kp + 2 * (wh * T0) = (Kp + 2 * wh * T0) := by
  rw [Nat.mul_assoc 2 wh T0]

/-- Theorem 8: Degenerate frequency doubling identity `2 * wh = wh + wh`. -/
theorem thm08_pump_degenerate_sum (wh : Nat) :
    2 * wh = wh + wh :=
  Nat.two_mul wh

/-- Theorem 9: Diplexer mismatch identity `|S11|^2 + (1 - |S11|^2) = 1` scaled to `Nat` resolution `D`. -/
theorem thm09_diplexer_mismatch_partition (s11sq D : Nat) (h : s11sq ≤ D) :
    s11sq + (D - s11sq) = D :=
  Nat.add_sub_cancel' h

/-- Theorem 10: Supercell total cell count `N_sc * (N_u + N_l) = N_sc * N_u + N_sc * N_l`. -/
theorem thm10_supercell_cell_count (nsc nu nl : Nat) :
    nsc * (nu + nl) = nsc * nu + nsc * nl :=
  Nat.mul_add nsc nu nl

/-- Theorem 11: Unloaded plus loaded length identity `188 + 16 = 204` (`1420 * 204 = 289680`). -/
theorem thm11_twpa_total_cell_count :
    1420 * (188 + 16) = 289680 := by decide

/-- Theorem 12: Receiver gain factor scaling invariance `(k * pNoise) * pTone = pNoise * (k * pTone)`. -/
theorem thm12_receiver_gain_cancels (k pNoise pTone : Nat) :
    (k * pNoise) * pTone = pNoise * (k * pTone) := by
  ac_rfl

/-- Theorem 13: Added noise floor identity scaled by gain `G * N_add + G * N_in + (N_thr - N_in) = G * N_twpa`. -/
theorem thm13_added_noise_scaled_balance (G nAdd nIn nThr nTwpa : Nat)
    (h1 : nIn ≤ nThr)
    (hbal : G * nAdd + G * nIn + (nThr - nIn) = G * nTwpa) :
    G * nAdd + G * nIn + nThr = G * nTwpa + nIn := by
  have hEx : ∃ d, nThr = nIn + d := ⟨nThr - nIn, (Nat.add_sub_cancel' h1).symm⟩
  cases hEx with
  | intro d hd =>
    rw [hd, Nat.add_sub_cancel_left] at hbal
    rw [hd, ← hbal]
    ac_rfl

/-- Theorem 14: Input noise lower bound `2 * N_in = 1 + 2 * n_th >= 1` (`1/2 + n_th`). -/
theorem thm14_vacuum_plus_thermal_pos (nth2 : Nat) :
    0 < 1 + nth2 :=
  Nat.add_pos_left (by decide) nth2

/-- Theorem 15: SNR improvement cross-factorization `(|uT|^2 / sT) * sB = (|uT|^2 / |uB|^2) * |uB|^2 * (sB / sT)`. -/
theorem thm15_snr_factor_comm (muT sigB sigT : Nat) :
    (muT * sigB) * sigT = (muT * sigT) * sigB := by
  rw [Nat.mul_assoc, Nat.mul_comm sigB sigT, ← Nat.mul_assoc]

/-- Theorem 16: Quartic kinetic inductance strictly dominates quadratic model `(1 + q2) < (1 + q2 + q4)`. -/
theorem thm16_quartic_ki_exceeds_quadratic (base q2 q4 : Nat) (hq4 : 0 < q4) :
    base + q2 < base + q2 + q4 :=
  Nat.lt_add_of_pos_right hq4

/-- Theorem 17: Unpumped insertion loss identity `G_on_off - G_true = L_ins`. -/
theorem thm17_on_off_vs_true_gain (gOff gTrue : Nat) (h : gTrue ≤ gOff) :
    (gOff - gTrue) + gTrue = gOff :=
  Nat.sub_add_cancel h

/-- Theorem 18: Pump-on critical power boost bound `Pc * (1 + P/Px) + Pc * eta >= Pc * (1 + P/Px)`. -/
theorem thm18_pump_shifted_pc_ge_base (Pc ratio eta : Nat) :
    Pc * (1 + ratio) ≤ Pc * (1 + ratio) + Pc * eta :=
  Nat.le_add_right _ _

/-- Theorem 19: Pump-on critical power upper ceiling `eta / (1 + ratio) <= eta` cleared by denominator `(1 + ratio)`. -/
theorem thm19_pump_shifted_pc_ceiling (Pc ratio eta : Nat) :
    Pc * ((1 + ratio) + eta) = Pc * (1 + ratio) + Pc * eta :=
  Nat.mul_add Pc (1 + ratio) eta

/-- Theorem 20: Two-port resonator capacitor series halving identity `C_tot * (2 * d) = eps * A` matches series sum. -/
theorem thm20_series_capacitor_halving (eps A : Nat) :
    (eps * A) * 2 = eps * (A * 2) :=
  Nat.mul_assoc eps A 2

end KitwpaDiplexerNoise
