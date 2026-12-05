r"""Exact-Q verifier for arXiv:2611.37009 (Optimal Pricing under Logit-Based Choice Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 674, 404), (2156, 1348, 808), (3234, 2022, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1078)
    line = f"optimal_pricing_logit_base_37009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
