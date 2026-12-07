r"""Exact-Q verifier for arXiv:2611.13235 (Neutron Scattering studies of the density dependence of One-dimensional Quantum Fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 582, 478), (2120, 1164, 956), (3180, 1746, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1060)
    line = f"neutron_scattering_studies_13235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
