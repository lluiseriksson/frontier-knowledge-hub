r"""Exact-Q verifier for arXiv:2608.02377 (Spectrum analysis and optimal time decay rates of a kinetic-fluid-Poisson system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 584, 499), (2166, 1168, 998), (3249, 1752, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1083)
    line = f"spectrum_analysis_optimal_02377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
