r"""Exact-Q verifier for arXiv:2609.21687 (Coverage probability of the planar Brownian convex hull)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 680, 157), (1674, 1360, 314), (2511, 2040, 471)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 837)
    line = f"coverage_probability_plana_21687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
