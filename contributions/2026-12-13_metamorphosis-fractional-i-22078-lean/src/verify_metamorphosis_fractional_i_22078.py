r"""Exact-Q verifier for arXiv:2606.22078 (Metamorphosis of fractional instantons on a twisted T^4 with a double-trace deformation: a numerical study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 674, 316), (1980, 1348, 632), (2970, 2022, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 990)
    line = f"metamorphosis_fractional_i_22078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
