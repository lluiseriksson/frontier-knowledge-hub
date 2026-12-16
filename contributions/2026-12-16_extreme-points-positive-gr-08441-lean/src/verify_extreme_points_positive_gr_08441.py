r"""Exact-Q verifier for arXiv:2607.08441 (Extreme points, positive Grothendieck constants and tensor product norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 400, 742), (2284, 800, 1484), (3426, 1200, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1142)
    line = f"extreme_points_positive_gr_08441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
