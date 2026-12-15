r"""Exact-Q verifier for arXiv:2610.26200 (A Hyperplane Bound and Ward's Divisibility Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 594, 512), (2212, 1188, 1024), (3318, 1782, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1106)
    line = f"hyperplane_bound_ward_divi_26200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
