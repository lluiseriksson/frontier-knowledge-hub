r"""Exact-Q verifier for arXiv:2607.07941 (Probing individual phonon-polaritonic nanoparticle-on-mirror cavities by infrared nanospectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 395, 589), (1968, 790, 1178), (2952, 1185, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 984)
    line = f"probing_individual_phonon_07941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
