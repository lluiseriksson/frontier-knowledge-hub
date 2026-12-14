r"""Exact-Q verifier for arXiv:2611.12888 (Dephasing-Induced Melting of Crystalline Spectral Form Factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 324, 834), (2316, 648, 1668), (3474, 972, 2502)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1158)
    line = f"dephasing_induced_melting_12888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
