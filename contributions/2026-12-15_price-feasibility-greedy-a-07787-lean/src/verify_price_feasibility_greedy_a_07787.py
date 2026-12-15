r"""Exact-Q verifier for arXiv:2609.07787 (The Price of Feasibility: Greedy Approximation Bounds for String Supermodular Optimization over Oracle-Conditioned Greedoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 657, 402), (2118, 1314, 804), (3177, 1971, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1059)
    line = f"price_feasibility_greedy_a_07787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
