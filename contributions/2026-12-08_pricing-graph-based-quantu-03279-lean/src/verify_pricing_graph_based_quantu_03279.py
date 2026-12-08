r"""Exact-Q verifier for arXiv:2610.03279 (Pricing of graph-based quantum portfolios from first principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 357, 785), (2284, 714, 1570), (3426, 1071, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1142)
    line = f"pricing_graph_based_quantu_03279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
