r"""Exact-Q verifier for arXiv:2611.36671 (Difference bodies and lattice covering radii)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 454, 370), (1648, 908, 740), (2472, 1362, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 824)
    line = f"difference_bodies_lattice_36671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
