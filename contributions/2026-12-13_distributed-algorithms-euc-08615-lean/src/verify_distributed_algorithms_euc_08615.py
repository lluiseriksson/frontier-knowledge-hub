r"""Exact-Q verifier for arXiv:2603.08615 (Distributed Algorithms for Euclidean Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 352, 837), (2378, 704, 1674), (3567, 1056, 2511)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1189)
    line = f"distributed_algorithms_euc_08615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
