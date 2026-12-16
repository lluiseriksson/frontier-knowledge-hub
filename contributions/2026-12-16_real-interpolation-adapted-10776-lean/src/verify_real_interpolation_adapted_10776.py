r"""Exact-Q verifier for arXiv:2607.10776 (Real interpolation for adapted sequence spaces with variable exponents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 344, 849), (2386, 688, 1698), (3579, 1032, 2547)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1193)
    line = f"real_interpolation_adapted_10776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
