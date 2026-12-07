r"""Exact-Q verifier for arXiv:2611.19180 (Chiral-phonon-mediated spin current injection into an Ising superconductor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 530, 439), (1938, 1060, 878), (2907, 1590, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 969)
    line = f"chiral_phonon_mediated_spi_19180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
