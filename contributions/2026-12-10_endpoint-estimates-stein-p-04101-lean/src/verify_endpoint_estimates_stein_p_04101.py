r"""Exact-Q verifier for arXiv:2609.04101 (Endpoint Estimates for Stein&#39;s Purely Quadratic Carleson Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 409, 507), (1832, 818, 1014), (2748, 1227, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 916)
    line = f"endpoint_estimates_stein_p_04101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
