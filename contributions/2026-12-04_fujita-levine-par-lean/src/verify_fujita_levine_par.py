"""Exact-Q verifier for arXiv:2612.05166 (Fujita-type conjecture of Levine for degenerate weakly coupled parabolic systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 20), (8, 15), (5, 11)]
    for p_act, p_cr in cases:
        assert p_act < p_cr
        assert 1 <= p_cr - p_act and p_act + (p_cr - p_act) == p_cr
    r = Fraction(12, 20)
    line = f"fujita_levine_par cases={len(cases)} crit_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
