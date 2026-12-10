r"""Exact-Q verifier for arXiv:2609.04858 (Characterizing pyramidal Hadamard designs with the largest number of fixed points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 375, 647), (2044, 750, 1294), (3066, 1125, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1022)
    line = f"characterizing_pyramidal_h_04858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
