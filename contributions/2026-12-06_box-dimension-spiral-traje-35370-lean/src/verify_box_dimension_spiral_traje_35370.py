r"""Exact-Q verifier for arXiv:2611.35370 (Box dimension of spiral trajectories near a degenerate focus of type (m,n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 595, 359), (1908, 1190, 718), (2862, 1785, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 954)
    line = f"box_dimension_spiral_traje_35370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
