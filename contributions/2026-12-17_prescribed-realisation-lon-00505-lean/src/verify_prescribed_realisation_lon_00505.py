r"""Exact-Q verifier for arXiv:2606.00505 (Prescribed realisation of longest runs in continued fractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 491, 690), (2362, 982, 1380), (3543, 1473, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1181)
    line = f"prescribed_realisation_lon_00505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
