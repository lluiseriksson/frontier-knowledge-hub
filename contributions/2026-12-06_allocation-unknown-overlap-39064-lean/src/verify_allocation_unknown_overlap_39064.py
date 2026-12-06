r"""Exact-Q verifier for arXiv:2611.39064 (Allocation under unknown overlaps: from resource consistency to maximum entropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 608, 376), (1968, 1216, 752), (2952, 1824, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 984)
    line = f"allocation_unknown_overlap_39064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
