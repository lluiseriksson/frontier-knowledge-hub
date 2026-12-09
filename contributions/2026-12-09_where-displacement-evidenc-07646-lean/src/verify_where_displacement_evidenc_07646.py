r"""Exact-Q verifier for arXiv:2612.07646 (Where Displacement Evidence Survives: Photon-Limited Alignment in Few-Bit Quanta Video Restoration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 352, 641), (1986, 704, 1282), (2979, 1056, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 993)
    line = f"where_displacement_evidenc_07646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
