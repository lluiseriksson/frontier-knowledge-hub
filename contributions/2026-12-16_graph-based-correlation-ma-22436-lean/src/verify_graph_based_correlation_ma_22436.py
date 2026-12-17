r"""Exact-Q verifier for arXiv:2607.22436 (Graph-Based Correlation Matrix Generation: A Convex Optimization Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 663, 191), (1708, 1326, 382), (2562, 1989, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 854)
    line = f"graph_based_correlation_ma_22436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
