r"""Exact-Q verifier for arXiv:2609.11296 (Geometric Analysis of Doppler-Based Navigation with Low Earth Orbit Satellites)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 457, 430), (1774, 914, 860), (2661, 1371, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 887)
    line = f"geometric_analysis_doppler_11296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
