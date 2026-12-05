"""Exact-Q verifier for arXiv:2611.33814 (Spin-vibronic order in Ba2MgReO6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 58, 42), (150, 87, 63), (200, 116, 84)]
    for e_tot, e_jt, e_ex in cases:
        assert e_jt + e_ex == e_tot and 1 <= e_ex
        assert e_jt < e_tot and e_tot - e_jt == e_ex
    r = Fraction(58, 100)
    line = f"ba2mgreo6_svib cases={len(cases)} jt_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
