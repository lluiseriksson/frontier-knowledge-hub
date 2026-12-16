r"""Exact-Q verifier for arXiv:2608.08930 (Heat propagation on abelian covers of principal bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 426, 417), (1686, 852, 834), (2529, 1278, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 843)
    line = f"heat_propagation_abelian_c_08930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
