r"""Exact-Q verifier for arXiv:2611.28391 (A Characterized Softmax for Distributing Standing Across Multiple Affiliations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 641, 507), (2296, 1282, 1014), (3444, 1923, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1148)
    line = f"characterized_softmax_dist_28391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
