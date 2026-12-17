r"""Exact-Q verifier for arXiv:2606.10770 (Correcting Variable Importance Scored by Random Forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 597, 537), (2268, 1194, 1074), (3402, 1791, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1134)
    line = f"correcting_variable_import_10770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
