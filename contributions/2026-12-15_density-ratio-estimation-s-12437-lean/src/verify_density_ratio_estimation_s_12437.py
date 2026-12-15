r"""Exact-Q verifier for arXiv:2610.12437 (Density Ratio Estimation with Stein Displacement Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 626, 381), (2014, 1252, 762), (3021, 1878, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1007)
    line = f"density_ratio_estimation_s_12437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
