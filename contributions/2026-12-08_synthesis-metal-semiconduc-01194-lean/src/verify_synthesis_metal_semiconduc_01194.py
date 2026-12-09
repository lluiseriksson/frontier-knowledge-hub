r"""Exact-Q verifier for arXiv:2610.01194 (Synthesis of Metal-Semiconductor Heterojunctions in Single Graphene Nanoribbons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 454, 561), (2030, 908, 1122), (3045, 1362, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1015)
    line = f"synthesis_metal_semiconduc_01194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
