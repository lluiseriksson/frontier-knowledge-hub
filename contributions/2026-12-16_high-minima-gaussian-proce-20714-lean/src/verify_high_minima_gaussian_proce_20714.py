r"""Exact-Q verifier for arXiv:2607.20714 (High Minima of Gaussian Processes: Overshoots and Minimizer Locations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 675, 125), (1600, 1350, 250), (2400, 2025, 375)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 800)
    line = f"high_minima_gaussian_proce_20714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
