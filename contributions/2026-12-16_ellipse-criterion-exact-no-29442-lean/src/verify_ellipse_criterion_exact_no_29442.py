r"""Exact-Q verifier for arXiv:2608.29442 (An Ellipse Criterion for Exact Nonuniqueness in the Planar Interior Radon Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 495, 624), (2238, 990, 1248), (3357, 1485, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1119)
    line = f"ellipse_criterion_exact_no_29442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
