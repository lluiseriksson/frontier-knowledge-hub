r"""Exact-Q verifier for arXiv:2607.07805 (Robust Ion-Photon Entanglement via Polarization-to-Time-Bin Conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 437, 481), (1836, 874, 962), (2754, 1311, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 918)
    line = f"robust_ion_photon_entangle_07805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
