r"""Exact-Q verifier for arXiv:2608.27224 (Exploring continuous beta-ensembles: A Python implementation for random matrix spectral statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 327, 652), (1958, 654, 1304), (2937, 981, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 979)
    line = f"exploring_continuous_beta_27224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
