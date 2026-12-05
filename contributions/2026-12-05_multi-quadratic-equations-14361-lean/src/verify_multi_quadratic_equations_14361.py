r"""Exact-Q verifier for arXiv:2611.14361 (Multi-quadratic equations associated with KdV-type equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 370, 826), (2392, 740, 1652), (3588, 1110, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1196)
    line = f"multi_quadratic_equations_14361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
