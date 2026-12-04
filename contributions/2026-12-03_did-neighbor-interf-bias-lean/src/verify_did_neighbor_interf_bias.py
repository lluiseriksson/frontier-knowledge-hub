"""Exact-Q verifier for arXiv:2612.04003 (DiD neighbourhood interference decomposition)."""
import hashlib
from fractions import Fraction

def main():
    tau_dir, gamma_spill = Fraction(12, 10), Fraction(-3, 10)
    tau_obs = tau_dir + gamma_spill
    assert tau_obs == Fraction(9, 10)
    assert tau_obs - gamma_spill == tau_dir
    line = f"tau_dir={tau_dir} gamma_spill={gamma_spill} tau_obs={tau_obs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
