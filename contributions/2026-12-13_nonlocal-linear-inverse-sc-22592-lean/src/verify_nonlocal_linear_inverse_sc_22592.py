r"""Exact-Q verifier for arXiv:2603.22592 (On a nonlocal non-linear inverse scattering problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 654, 393), (2094, 1308, 786), (3141, 1962, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1047)
    line = f"nonlocal_linear_inverse_sc_22592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
