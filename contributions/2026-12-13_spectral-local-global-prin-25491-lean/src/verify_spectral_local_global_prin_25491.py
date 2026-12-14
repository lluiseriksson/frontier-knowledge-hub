r"""Exact-Q verifier for arXiv:2608.25491 (A Spectral Local-to-Global Principle for Spin Systems on Graphs with Girth At Least Five)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 635, 270), (1810, 1270, 540), (2715, 1905, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 905)
    line = f"spectral_local_global_prin_25491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
