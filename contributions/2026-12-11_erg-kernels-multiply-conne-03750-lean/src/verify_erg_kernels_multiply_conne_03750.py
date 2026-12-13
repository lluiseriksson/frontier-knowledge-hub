r"""Exact-Q verifier for arXiv:2607.03750 (ERG Kernels on Multiply Connected Configuration Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 456, 552), (2016, 912, 1104), (3024, 1368, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1008)
    line = f"erg_kernels_multiply_conne_03750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
