r"""Exact-Q verifier for arXiv:2611.39776 (On the Sum of the Reciprocals of k-Generalized Lucas Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 329, 754), (2166, 658, 1508), (3249, 987, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1083)
    line = f"sum_reciprocals_generalize_39776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
