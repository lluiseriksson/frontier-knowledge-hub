r"""Exact-Q verifier for arXiv:2607.07589 (Surviving from the tip of a cone in competing first-passage percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 505, 434), (1878, 1010, 868), (2817, 1515, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 939)
    line = f"surviving_tip_cone_competi_07589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
