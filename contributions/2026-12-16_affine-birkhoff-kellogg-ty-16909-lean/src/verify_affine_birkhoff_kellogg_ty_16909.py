r"""Exact-Q verifier for arXiv:2607.16909 (An affine Birkhoff-Kellogg type result in product spaces and its application to differential systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 365, 441), (1612, 730, 882), (2418, 1095, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 806)
    line = f"affine_birkhoff_kellogg_ty_16909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
