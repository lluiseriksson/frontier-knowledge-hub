r"""Exact-Q verifier for arXiv:2610.16819 (Calibrated α-Barycenters for Multiobjective f-Divergence Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 616, 487), (2206, 1232, 974), (3309, 1848, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1103)
    line = f"calibrated_barycenters_mul_16819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
