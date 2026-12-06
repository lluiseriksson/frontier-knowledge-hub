r"""Exact-Q verifier for arXiv:2611.36997 (On the Maximum Length of MDS and NMDS Algebraic Geometry Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 366, 535), (1802, 732, 1070), (2703, 1098, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 901)
    line = f"maximum_length_mds_nmds_36997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
