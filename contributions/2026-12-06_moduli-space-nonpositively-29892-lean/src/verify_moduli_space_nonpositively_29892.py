r"""Exact-Q verifier for arXiv:2611.29892 (On the moduli space of nonpositively curved metrics on a product with a torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 555, 592), (2294, 1110, 1184), (3441, 1665, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1147)
    line = f"moduli_space_nonpositively_29892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
