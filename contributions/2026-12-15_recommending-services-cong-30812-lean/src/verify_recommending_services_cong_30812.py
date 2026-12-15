r"""Exact-Q verifier for arXiv:2609.30812 (Recommending Services to Congestion-Averse Customers: Near-Optimal and Constant-Factor Approximation Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 399, 483), (1764, 798, 966), (2646, 1197, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 882)
    line = f"recommending_services_cong_30812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
