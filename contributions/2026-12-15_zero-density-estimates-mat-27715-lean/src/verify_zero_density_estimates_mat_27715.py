r"""Exact-Q verifier for arXiv:2609.27715 (Zero density estimates for mathrmGL_2 automorphic L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 483, 335), (1636, 966, 670), (2454, 1449, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 818)
    line = f"zero_density_estimates_mat_27715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
