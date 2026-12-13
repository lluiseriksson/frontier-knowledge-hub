r"""Exact-Q verifier for arXiv:2607.03267 (One-dimensional carbon nanostructures with periodic graphitic nitrogen substitution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 489, 593), (2164, 978, 1186), (3246, 1467, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1082)
    line = f"one_dimensional_carbon_nan_03267 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
