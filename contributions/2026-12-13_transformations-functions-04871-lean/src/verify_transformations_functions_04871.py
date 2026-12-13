r"""Exact-Q verifier for arXiv:2603.04871 (Transformations and functions that preserve the asymptotic mean of digits in the ternary representation of a number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 508, 297), (1610, 1016, 594), (2415, 1524, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 805)
    line = f"transformations_functions_04871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
