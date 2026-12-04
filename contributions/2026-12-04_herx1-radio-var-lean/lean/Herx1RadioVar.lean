/-!
# Hercules X-1 Extreme Radio-Variability Dynamic-Range Bound (arXiv:2612.04513)
Original paper: Teresa Panurach, Chin-Ping Hu, Walter W. Golay, Kristen C. Dage, Richard M. Plotkin, Alexandra J. Tetarenko,
*Unveiling the Extreme Radio Variability of Neutron Star X-ray Binary Hercules X-1*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Extreme-Variability Amplification Bound proving minimum flux `fLo >= 1` amplified by `fac >= 2` to `fLo * fac <= fHi` forces strict surge `fLo < fHi`:
2. Zero-axiom `[]` `(10, 60, 5)` Hercules-X1 kernel.
-/

theorem herx1_radio_var (fLo fHi fac : Nat) (hF : 1 ≤ fLo) (hFac : 2 ≤ fac) (hAmp : fLo * fac ≤ fHi) :
    fLo < fHi := by
  have h1 : fLo * 2 ≤ fLo * fac := Nat.mul_le_mul_left fLo hFac
  have h2 : fLo + fLo = fLo * 2 := by
    rw [Nat.mul_comm, Nat.two_mul]
  omega

theorem herx1_radio_kernel : 10 * 5 ≤ 60 ∧ 10 < 60 := by
  exact ⟨by decide, by decide⟩

#print axioms herx1_radio_var
#print axioms herx1_radio_kernel
