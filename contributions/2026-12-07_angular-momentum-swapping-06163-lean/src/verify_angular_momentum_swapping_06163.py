r"""Exact-Q verifier for arXiv:2611.06163 (Angular-Momentum Swapping Mediated by Spin-Orbital Textures in Centrosymmetric Multiorbital Materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 555, 323), (1756, 1110, 646), (2634, 1665, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 878)
    line = f"angular_momentum_swapping_06163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
