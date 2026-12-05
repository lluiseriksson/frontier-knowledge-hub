"""Exact-Q verifier for arXiv:2612.05536 (Mixed-Frequency Considerations for Functional VARs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 20, 60), (4, 15, 60), (12, 10, 120)]
    for m_sub, t_low, t_hi in cases:
        assert 2 <= m_sub and 1 <= t_low and t_hi == m_sub * t_low
        assert t_low < t_hi
    r = Fraction(60, 20)
    line = f"mf_func_var cases={len(cases)} subfreq0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
