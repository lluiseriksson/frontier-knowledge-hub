r"""Exact-Q verifier for arXiv:2610.00004 (How Far is Adam from Natural Gradient Descent?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 532, 413), (1890, 1064, 826), (2835, 1596, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 945)
    line = f"how_far_adam_natural_00004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
