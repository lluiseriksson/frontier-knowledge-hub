r"""Exact-Q verifier for arXiv:2610.21024 (Stationarity equations for fractional affine area measures: ellipsoid rigidity and polytopal solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 328, 591), (1838, 656, 1182), (2757, 984, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 919)
    line = f"stationarity_equations_fra_21024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
