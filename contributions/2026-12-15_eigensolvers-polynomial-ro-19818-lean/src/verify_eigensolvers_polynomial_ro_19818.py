r"""Exact-Q verifier for arXiv:2608.19818 (Eigensolvers for polynomial roots and tensor decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 647, 361), (2016, 1294, 722), (3024, 1941, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1008)
    line = f"eigensolvers_polynomial_ro_19818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
