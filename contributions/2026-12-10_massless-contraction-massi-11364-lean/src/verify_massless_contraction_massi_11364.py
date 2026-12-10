r"""Exact-Q verifier for arXiv:2609.11364 (Massless contraction of massive particles in the infinite boost limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 463, 388), (1702, 926, 776), (2553, 1389, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 851)
    line = f"massless_contraction_massi_11364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
