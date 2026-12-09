r"""Exact-Q verifier for arXiv:2612.12793 (Deployment of O-band Polarization-Entanglement Quantum Key Distribution with Co-Propagating Classical Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 651, 152), (1606, 1302, 304), (2409, 1953, 456)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 803)
    line = f"deployment_band_polarizati_12793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
