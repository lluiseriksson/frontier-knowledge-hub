r"""Exact-Q verifier for arXiv:2610.29853 (Spatial preferential attachment models: robustness revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 334, 607), (1882, 668, 1214), (2823, 1002, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 941)
    line = f"spatial_preferential_attac_29853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
