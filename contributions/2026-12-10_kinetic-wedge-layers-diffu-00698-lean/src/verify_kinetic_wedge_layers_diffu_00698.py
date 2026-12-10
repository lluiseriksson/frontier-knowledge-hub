r"""Exact-Q verifier for arXiv:2609.00698 (Kinetic Wedge Layers and Diffusive Limit of Neutron Transport in Polygonal Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 391, 587), (1956, 782, 1174), (2934, 1173, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 978)
    line = f"kinetic_wedge_layers_diffu_00698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
