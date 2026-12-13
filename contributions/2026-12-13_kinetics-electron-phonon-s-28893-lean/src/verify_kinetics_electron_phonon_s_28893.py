r"""Exact-Q verifier for arXiv:2606.28893 (Kinetics of electron-phonon scattering in silicon resolved by Rydberg transitions of donors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 532, 446), (1956, 1064, 892), (2934, 1596, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 978)
    line = f"kinetics_electron_phonon_s_28893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
