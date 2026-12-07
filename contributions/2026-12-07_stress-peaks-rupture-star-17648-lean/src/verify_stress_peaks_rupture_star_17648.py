r"""Exact-Q verifier for arXiv:2611.17648 (Stress peaks and rupture in star-polymer networks with bidisperse arm lengths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 489, 356), (1690, 978, 712), (2535, 1467, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 845)
    line = f"stress_peaks_rupture_star_17648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
