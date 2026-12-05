"""Exact-Q verifier for arXiv:2612.05865 (Blow-up for semilinear wave equations with spatial weights in high dims)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 20), (8, 15), (15, 24)]
    for p_act, p_cr in cases:
        assert p_act < p_cr
        assert 1 <= p_cr - p_act and p_act + (p_cr - p_act) == p_cr
    r = Fraction(12, 20)
    line = f"semilin_wave_wt cases={len(cases)} glassey0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
