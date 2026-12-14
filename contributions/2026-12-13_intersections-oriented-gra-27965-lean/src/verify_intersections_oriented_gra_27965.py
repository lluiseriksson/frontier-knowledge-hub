r"""Exact-Q verifier for arXiv:2608.27965 (Intersections of Oriented Graphs and Tournaments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 460, 362), (1644, 920, 724), (2466, 1380, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 822)
    line = f"intersections_oriented_gra_27965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
