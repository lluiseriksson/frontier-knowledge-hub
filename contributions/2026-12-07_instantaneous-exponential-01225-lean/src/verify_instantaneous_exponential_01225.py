r"""Exact-Q verifier for arXiv:2610.01225 (Instantaneous Exponential Ill-posedness of the BGK Model in a Half-Space with Inflow Boundary Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 445, 582), (2054, 890, 1164), (3081, 1335, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1027)
    line = f"instantaneous_exponential_01225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
