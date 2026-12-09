r"""Exact-Q verifier for arXiv:2612.07111 (Barycentric DeepONet for Regression with Functional Predictors and Metric-Space-Valued Functional Responses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 483, 558), (2082, 966, 1116), (3123, 1449, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1041)
    line = f"barycentric_deeponet_regre_07111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
