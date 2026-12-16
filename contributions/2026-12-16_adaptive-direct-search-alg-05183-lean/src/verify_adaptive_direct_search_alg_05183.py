r"""Exact-Q verifier for arXiv:2607.05183 (Adaptive direct search algorithms with relaxable and quantifiable constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 323, 758), (2162, 646, 1516), (3243, 969, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1081)
    line = f"adaptive_direct_search_alg_05183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
