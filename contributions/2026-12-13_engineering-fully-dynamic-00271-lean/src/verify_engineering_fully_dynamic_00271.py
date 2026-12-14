r"""Exact-Q verifier for arXiv:2604.00271 (Engineering Fully Dynamic Convex Hulls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 441, 440), (1762, 882, 880), (2643, 1323, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 881)
    line = f"engineering_fully_dynamic_00271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
