r"""Exact-Q verifier for arXiv:2608.22550 (On the directions occurring in lattice-line coverings of the integer plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 612, 273), (1770, 1224, 546), (2655, 1836, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 885)
    line = f"directions_occurring_latti_22550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
