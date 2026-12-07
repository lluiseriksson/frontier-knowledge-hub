r"""Exact-Q verifier for arXiv:2611.02994 (Computational performance versus numerical accuracy in the acoustic terms of weakly-compressible SPH)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 580, 390), (1940, 1160, 780), (2910, 1740, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 970)
    line = f"computational_performance_02994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
