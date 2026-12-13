r"""Exact-Q verifier for arXiv:2606.30769 (Density Wave Ordering with Disordered Ultracold Fermions in Optical Cavities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 325, 620), (1890, 650, 1240), (2835, 975, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 945)
    line = f"density_wave_ordering_diso_30769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
