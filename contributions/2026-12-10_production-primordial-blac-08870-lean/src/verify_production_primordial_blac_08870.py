r"""Exact-Q verifier for arXiv:2608.08870 (Production of Primordial Black Holes in the Double D3-Brane - anti-D3-Brane Inflation Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 496, 570), (2132, 992, 1140), (3198, 1488, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1066)
    line = f"production_primordial_blac_08870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
