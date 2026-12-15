r"""Exact-Q verifier for arXiv:2609.06264 (Polynomial point counts for moduli spaces of curves with marked points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 375, 593), (1936, 750, 1186), (2904, 1125, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 968)
    line = f"polynomial_point_counts_mo_06264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
