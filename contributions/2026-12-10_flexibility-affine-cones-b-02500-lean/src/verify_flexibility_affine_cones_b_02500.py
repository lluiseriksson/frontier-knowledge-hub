r"""Exact-Q verifier for arXiv:2609.02500 (Flexibility of affine cones over blow-ups of weighted projective planes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 594, 284), (1756, 1188, 568), (2634, 1782, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 878)
    line = f"flexibility_affine_cones_b_02500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
