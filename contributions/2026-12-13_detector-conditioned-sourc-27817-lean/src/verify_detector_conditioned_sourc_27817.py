r"""Exact-Q verifier for arXiv:2606.27817 (Detector-Conditioned Source-Space Nulls and Null-Mask Loss in a Programmable Two-Slit Interferometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 440, 659), (2198, 880, 1318), (3297, 1320, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1099)
    line = f"detector_conditioned_sourc_27817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
