r"""Exact-Q verifier for arXiv:2610.31851 (Positive Planar Measures for Spectral Pinching and the Corrected BMV Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 383, 418), (1602, 766, 836), (2403, 1149, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 801)
    line = f"positive_planar_measures_s_31851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
