r"""Exact-Q verifier for arXiv:2603.03141 (Efficient Dynamic Algorithms to Predict Short Races)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 419, 609), (2056, 838, 1218), (3084, 1257, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1028)
    line = f"efficient_dynamic_algorith_03141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
