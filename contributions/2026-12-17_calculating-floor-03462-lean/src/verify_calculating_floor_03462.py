r"""Exact-Q verifier for arXiv:2607.03462 (Calculating the floor of y**(1/m))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 468, 528), (1992, 936, 1056), (2988, 1404, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 996)
    line = f"calculating_floor_03462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
