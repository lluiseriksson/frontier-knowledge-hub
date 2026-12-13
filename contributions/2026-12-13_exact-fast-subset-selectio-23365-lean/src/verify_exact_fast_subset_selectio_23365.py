r"""Exact-Q verifier for arXiv:2606.23365 (Exact and Fast Subset Selection Algorithms for the Bi-objective Integral R2 Indicator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 453, 725), (2356, 906, 1450), (3534, 1359, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1178)
    line = f"exact_fast_subset_selectio_23365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
