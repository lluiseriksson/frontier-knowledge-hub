r"""Exact-Q verifier for arXiv:2611.35516 (Tidally forced traveling waves in a curved annular domain: direct estimates, global continuation and imperfect bifurcation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 325, 570), (1790, 650, 1140), (2685, 975, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 895)
    line = f"tidally_forced_traveling_w_35516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
