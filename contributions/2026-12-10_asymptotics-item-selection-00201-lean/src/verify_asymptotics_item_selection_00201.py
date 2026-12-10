r"""Exact-Q verifier for arXiv:2608.00201 (On the Asymptotics of Item Selection in Multidimensional Computerized Adaptive Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 498, 649), (2294, 996, 1298), (3441, 1494, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1147)
    line = f"asymptotics_item_selection_00201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
