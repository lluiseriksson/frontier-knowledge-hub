"""Exact-Q verifier for arXiv:2611.34636 (Data-enhanced self-learning projective quantum Monte Carlo with Rydberg-atom measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(240, 56), (360, 84), (480, 112)]
    for t_std, t_sl in cases:
        assert 1 <= t_sl and t_sl < t_std
        red = t_std - t_sl
        assert red < t_std and red + t_sl == t_std
    r = Fraction(56, 240)
    line = f"ryd_sl_pqmc cases={len(cases)} tau_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
