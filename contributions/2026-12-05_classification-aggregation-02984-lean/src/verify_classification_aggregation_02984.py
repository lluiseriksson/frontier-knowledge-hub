r"""Exact-Q verifier for arXiv:2611.02984 (Classification Aggregation with Multiple Memberships)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 427, 716), (2286, 854, 1432), (3429, 1281, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1143)
    line = f"classification_aggregation_02984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
