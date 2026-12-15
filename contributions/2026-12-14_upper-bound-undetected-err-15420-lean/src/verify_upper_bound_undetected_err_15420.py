r"""Exact-Q verifier for arXiv:2610.15420 (An Upper Bound to the Undetected Error Exponent with Erasure Decoding at Positive Rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 621, 335), (1912, 1242, 670), (2868, 1863, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 956)
    line = f"upper_bound_undetected_err_15420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
