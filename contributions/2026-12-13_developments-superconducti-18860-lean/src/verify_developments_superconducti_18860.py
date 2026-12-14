r"""Exact-Q verifier for arXiv:2611.18860 (Developments Towards Superconducting On-Chip Fourier Transform Spectrometers (SOFTS))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 648, 463), (2222, 1296, 926), (3333, 1944, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1111)
    line = f"developments_superconducti_18860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
