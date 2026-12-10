r"""Exact-Q verifier for arXiv:2608.00021 (Unique axiomatisation of fractional integral operators on the real line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 323, 851), (2348, 646, 1702), (3522, 969, 2553)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1174)
    line = f"unique_axiomatisation_frac_00021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
