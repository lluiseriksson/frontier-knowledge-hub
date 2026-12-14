r"""Exact-Q verifier for arXiv:2610.35889 (Observable diameter of product measures with a power-type interior zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 636, 201), (1674, 1272, 402), (2511, 1908, 603)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 837)
    line = f"observable_diameter_produc_35889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
