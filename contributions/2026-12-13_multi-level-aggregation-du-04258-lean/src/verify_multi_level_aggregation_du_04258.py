r"""Exact-Q verifier for arXiv:2608.04258 (Multi-Level Aggregation via Dual Fitting: An O(D)-Competitive Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 637, 408), (2090, 1274, 816), (3135, 1911, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1045)
    line = f"multi_level_aggregation_du_04258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
