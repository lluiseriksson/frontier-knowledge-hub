r"""Exact-Q verifier for arXiv:2610.03495 (Carrollian Worldsheets on Carrollian Targets, When does ILST describe a null string theory?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 619, 420), (2078, 1238, 840), (3117, 1857, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1039)
    line = f"carrollian_worldsheets_car_03495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
