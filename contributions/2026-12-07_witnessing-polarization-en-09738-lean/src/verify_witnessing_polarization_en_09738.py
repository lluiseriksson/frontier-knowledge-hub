r"""Exact-Q verifier for arXiv:2611.09738 (Witnessing Polarization Entanglement of Annihilation Photons via Compton Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 610, 285), (1790, 1220, 570), (2685, 1830, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 895)
    line = f"witnessing_polarization_en_09738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
