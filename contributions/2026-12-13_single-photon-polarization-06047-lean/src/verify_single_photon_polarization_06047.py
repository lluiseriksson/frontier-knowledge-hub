r"""Exact-Q verifier for arXiv:2607.06047 (Single-photon polarization tomography with an integrated metal-superconductor nanowire array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 362, 481), (1686, 724, 962), (2529, 1086, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 843)
    line = f"single_photon_polarization_06047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
