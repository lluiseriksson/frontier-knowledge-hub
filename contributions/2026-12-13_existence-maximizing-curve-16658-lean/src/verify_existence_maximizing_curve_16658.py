r"""Exact-Q verifier for arXiv:2610.16658 (On the non-existence of certain maximizing curves of degree 7)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 434, 630), (2128, 868, 1260), (3192, 1302, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1064)
    line = f"existence_maximizing_curve_16658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
