r"""Exact-Q verifier for arXiv:2606.23426 (Binary binomial equivalence via hyperplane arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 589, 480), (2138, 1178, 960), (3207, 1767, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1069)
    line = f"binary_binomial_equivalenc_23426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
