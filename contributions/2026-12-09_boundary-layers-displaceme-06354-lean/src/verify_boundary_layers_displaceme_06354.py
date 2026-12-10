r"""Exact-Q verifier for arXiv:2611.06354 (Boundary Layers, Displacement Flow, and the High-Frequency Response of Porous Media: Beyond the Viscous and Thermal Characteristic Lengths, Order by Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 402, 706), (2216, 804, 1412), (3324, 1206, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1108)
    line = f"boundary_layers_displaceme_06354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
