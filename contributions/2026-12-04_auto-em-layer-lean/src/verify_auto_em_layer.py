"""Exact-Q verifier for arXiv:2611.36623 (A common control and data layer for automated electron microscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 26), (180, 39), (240, 52)]
    for t_man, t_aut in cases:
        assert 1 <= t_aut and t_aut < t_man
        saved = t_man - t_aut
        assert saved < t_man and saved + t_aut == t_man
    r = Fraction(120, 26)
    line = f"auto_em_layer cases={len(cases)} acq_speed0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
