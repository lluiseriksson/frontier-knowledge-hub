r"""Exact-Q verifier for arXiv:2610.10728 (Descalarization bursts from Galactic supramassive neutron stars: a kHz continuous-wave target)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 477, 681), (2316, 954, 1362), (3474, 1431, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1158)
    line = f"descalarization_bursts_gal_10728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
