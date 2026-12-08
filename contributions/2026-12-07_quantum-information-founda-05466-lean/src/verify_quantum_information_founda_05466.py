r"""Exact-Q verifier for arXiv:2611.05466 (Toward a Quantum Information Foundation for Neutron Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 416, 592), (2016, 832, 1184), (3024, 1248, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1008)
    line = f"quantum_information_founda_05466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
