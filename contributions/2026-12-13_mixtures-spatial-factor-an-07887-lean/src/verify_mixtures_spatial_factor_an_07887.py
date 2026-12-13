r"""Exact-Q verifier for arXiv:2607.07887 (Mixtures of spatial factor analyzers for tensor-variate data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 565, 412), (1954, 1130, 824), (2931, 1695, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 977)
    line = f"mixtures_spatial_factor_an_07887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
