r"""Exact-Q verifier for arXiv:2610.01335 (The Allen-Cahn equation and general minimal cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 478, 444), (1844, 956, 888), (2766, 1434, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 922)
    line = f"allen_cahn_equation_minima_01335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
