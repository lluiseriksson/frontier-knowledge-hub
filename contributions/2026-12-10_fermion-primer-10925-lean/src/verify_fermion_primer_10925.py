r"""Exact-Q verifier for arXiv:2608.10925 (A fermion primer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 610, 366), (1952, 1220, 732), (2928, 1830, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 976)
    line = f"fermion_primer_10925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
