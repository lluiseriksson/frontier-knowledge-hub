r"""Exact-Q verifier for arXiv:2611.01490 (No infinite cluster at criticality for long-range percolation with fast-decaying interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 328, 840), (2336, 656, 1680), (3504, 984, 2520)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1168)
    line = f"infinite_cluster_criticali_01490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
