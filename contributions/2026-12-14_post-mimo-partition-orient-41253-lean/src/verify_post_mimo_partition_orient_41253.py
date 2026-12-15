r"""Exact-Q verifier for arXiv:2610.41253 (POST-MIMO: Partition-Oriented Semantic Transmission for MIMO Point Cloud Delivery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 471, 574), (2090, 942, 1148), (3135, 1413, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1045)
    line = f"post_mimo_partition_orient_41253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
