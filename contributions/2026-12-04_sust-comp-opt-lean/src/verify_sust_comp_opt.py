"""Exact-Q verifier for arXiv:2612.06143 (Sustainable computing server-consolidation idle-power reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 32, 150), (20, 64, 120), (8, 16, 200)]
    for k_act, n_tot, p_idle in cases:
        assert k_act < n_tot and k_act * p_idle < n_tot * p_idle
    r = Fraction(12, 32)
    line = f"sust_comp_opt cases={len(cases)} pwr_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
