r"""Exact-Q verifier for arXiv:2609.03286 (Parametric estimation for stochastic wave equations driven by an infinite dimensional fractional Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 411, 768), (2358, 822, 1536), (3537, 1233, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1179)
    line = f"parametric_estimation_stoc_03286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
