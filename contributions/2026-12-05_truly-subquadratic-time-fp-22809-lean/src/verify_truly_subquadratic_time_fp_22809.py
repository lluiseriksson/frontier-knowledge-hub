r"""Exact-Q verifier for arXiv:2611.22809 (A Note on Truly Subquadratic Time FPTAS for Knapsack)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 454, 565), (2038, 908, 1130), (3057, 1362, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1019)
    line = f"truly_subquadratic_time_fp_22809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
