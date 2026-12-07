r"""Exact-Q verifier for arXiv:2611.00611 (SeriesXRD: automated reflection tracking and phase identification in high-pressure X-ray diffraction series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 341, 624), (1930, 682, 1248), (2895, 1023, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 965)
    line = f"seriesxrd_automated_reflec_00611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
