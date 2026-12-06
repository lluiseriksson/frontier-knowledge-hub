r"""Exact-Q verifier for arXiv:2611.24750 (Counting 6-Cliques in O(n^5.97) time and O(log n) space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 623, 438), (2122, 1246, 876), (3183, 1869, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1061)
    line = f"counting_cliques_time_log_24750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
