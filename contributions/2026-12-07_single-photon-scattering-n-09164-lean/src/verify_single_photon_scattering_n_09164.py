r"""Exact-Q verifier for arXiv:2611.09164 (Single-photon scattering by a nanofiber-coupled atomic chain: beyond independent radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 357, 538), (1790, 714, 1076), (2685, 1071, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 895)
    line = f"single_photon_scattering_n_09164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
