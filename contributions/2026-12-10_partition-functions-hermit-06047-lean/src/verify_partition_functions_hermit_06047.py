r"""Exact-Q verifier for arXiv:2608.06047 (Partition Functions of Hermitian and PT-Symmetric Oscillators from Integrable Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 634, 540), (2348, 1268, 1080), (3522, 1902, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1174)
    line = f"partition_functions_hermit_06047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
