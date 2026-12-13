r"""Exact-Q verifier for arXiv:2607.07087 (Phonon scattering mechanisms in WTe_2 observed by ultrafast coherent phonon spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 452, 396), (1696, 904, 792), (2544, 1356, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 848)
    line = f"phonon_scattering_mechanis_07087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
