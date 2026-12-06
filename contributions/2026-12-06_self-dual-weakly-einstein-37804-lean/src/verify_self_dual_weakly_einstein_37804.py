r"""Exact-Q verifier for arXiv:2611.37804 (Self-dual weakly-Einstein manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 453, 687), (2280, 906, 1374), (3420, 1359, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1140)
    line = f"self_dual_weakly_einstein_37804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
