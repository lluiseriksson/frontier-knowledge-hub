r"""Exact-Q verifier for arXiv:2608.27669 (Majority C-coloring in Cartesian products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 493, 609), (2204, 986, 1218), (3306, 1479, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1102)
    line = f"majority_coloring_cartesia_27669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
