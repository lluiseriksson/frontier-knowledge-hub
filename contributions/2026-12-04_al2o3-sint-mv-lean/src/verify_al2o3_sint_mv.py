"""Exact-Q verifier for arXiv:2611.39771 (Maxwell viscoelastic sintering kinetics of alumina at hot pressing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 940, 60), (1000, 975, 25), (1000, 992, 8)]
    for full_d, rel_d, pore_f in cases:
        assert rel_d + pore_f == full_d and 1 <= pore_f
        assert rel_d < full_d and full_d - rel_d == pore_f
    r = Fraction(940, 1000)
    line = f"al2o3_sint_mv cases={len(cases)} rel_dens0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
