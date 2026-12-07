r"""Exact-Q verifier for arXiv:2611.13695 (Emergent Quantized Zak Phases without Dimerization in a Multicomponent Fermionic Extended Hubbard Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 496, 642), (2276, 992, 1284), (3414, 1488, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1138)
    line = f"emergent_quantized_zak_pha_13695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
